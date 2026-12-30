"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.857, 9.217289),
    2: (5.168, 24.8046),
    3: (2.04, 47.69943),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 3.7578e-05, 7.2107e-08, -6.4255e-10, -1.2552e-11, 2.2453e-13),
    8: (0.0, 4.3632e-05, 2.4093e-07, -4.1143e-10, -4.0459e-11, 4.3122e-13),
    10: (0.0, 5.3459e-06, 1.0294e-07, -4.6518e-09, 7.7993e-11, 1.3476e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (22.226, 1.8, 1.5168),  # 1
        (260.756, 0.95, None),
        (-17.957, 1.0, 1.77551),
        (-63.336, 4.675, None),
        (35.604, 3.5, 1.5168),  # 5
        (-16.184, 2.0, None),
        (0.0, d7, None),
        (-34.374, 4.0, 1.7552),
        (-30.29, 6.0, None),
        (-10.772, 1.044, 1.7495),  # 10
        (-39.13, d11, None),  # 11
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
