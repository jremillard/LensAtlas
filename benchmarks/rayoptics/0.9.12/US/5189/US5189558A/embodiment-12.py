"""Zoom lens, 10 elements, 6.7 to 50.44 mm, f/1.43 to 2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d25
    1: (0.8, 13.844, 4.76, 3.608, 0.009994),
    2: (11.933, 6.422, 2.51, 5.858, 0.009674),
    3: (19.316, 1.5, 6.762, 1.606, 0.008547),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0001043, -4.971e-07, 2.0608e-09),
    18: (0.0, -0.00020376, -2.2521e-06, 2.915e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (48.9885, 1.5, 1.84666),  # 1
        (24.8892, 4.5, 1.60311),
        (-377.4066, 0.15, None),
        (23.454, 3.4, 1.63854),
        (100.3216, d5, None),  # 5
        (104.0635, 1.1, 1.6968),
        (7.2555, 2.6, None),
        (-9.8423, 1.0, 1.60311),
        (10.3952, 2.0, 1.84666),
        (95.3109, d10, None),  # 10
        (0.0, 1.5, None),
        (11.796, 4.0, 1.60311),
        (-33.4377, 0.2, None),
        (11.0871, 2.65, 1.56873),
        (33.0044, 0.35, None),  # 15
        (106.7443, 0.9, 1.84666),
        (10.3881, d17, None),
        (13.2932, 3.1, 1.56873),
        (-19.6489, d19, None),
        (0.0, 1.0, 1.51633),  # 20
        (0.0, 0.7, None),
        (0.0, 5.86, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
