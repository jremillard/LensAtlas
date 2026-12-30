"""Zoom lens, 9 elements, 23.3 to 87.19 mm, f/5.7 to 9.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (2.245, 7.251, 3.926311),
    2: (7.898, 1.598, 47.246817),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0071544, -7.383967e-05, -6.444249e-07, -4.47509e-09, -2.929433e-11),
    15: (-0.5303692, 8.646637e-05, 8.99829e-07, 6.119405e-09, 3.208212e-11),
    16: (-2.4509851, 6.858445e-05, 4.413023e-07, 1.518316e-10, 1.875292e-11),
    17: (0.9779295, -1.696209e-05, -9.580998e-07, -3.717931e-09, 8.695185e-11),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (15.238, 2.37, 1.54977),  # 1
        (-43.248, 0.28, None),
        (-26.63, 1.0, 1.834),
        (11.946, 0.48, None),
        (8.516, 1.88, 1.48749),  # 5
        (1004.965, 2.0, None),
        (0.0, d7, None),
        (-5.5, 1.0, 1.5599),
        (-6.949, 0.1, None),
        (14.861, 2.49, 1.48749),  # 10
        (-13.653, 0.1, None),
        (33.108, 1.0, 1.834),
        (18.773, 0.84, None),
        (-147.781, 1.34, 1.77878),
        (-23.762, d15, None),  # 15
        (-11.002, 1.4, 1.49023),
        (-17.215, 1.6, None),
        (-9.896, 1.3, 1.67591),
        (0.0, d19, None),  # 19
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
