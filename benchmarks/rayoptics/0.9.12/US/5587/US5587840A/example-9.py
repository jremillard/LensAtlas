"""Zoom lens, 7 elements, 28.99 to 102.07 mm, f/4.95 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d13, d15
    1: (0.5, 3.23, 3.17, 11.12, 6.056141),
    2: (7.17, 4.64, 8.49, 5.8, 22.989274),
    3: (16.27, 7.33, 11.77, 2.52, 48.439822),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-2.62091, -8.67956e-06, 7.1359e-07, -5.15005e-09, -2.20112e-13),
    14: (-0.707946, 6.80725e-05, 4.83876e-07, -5.73541e-09, 1.484e-11),
}  # fmt: skip


def rows(d4, d6, d7, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (180.084, 3.31, 1.48749),  # 1
        (-35.781, 0.1, None),
        (-34.579, 1.25, 1.846659),
        (-129.114, d4, None),
        (15.101, 2.56, 1.728249),  # 5
        (22.704, d6, None),
        (0.0, d7, None),
        (-10.421, 1.13, 1.834),
        (-19.995, 0.38, None),
        (46.535, 3.26, 1.48749),  # 10
        (-18.39, 0.13, None),
        (260.225, 4.01, 1.583126),
        (-15.684, d13, None),
        (-11.34, 2.01, 1.743198),
        (-1674.919, d15, None),  # 15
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
