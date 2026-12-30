"""Zoom lens, 6 elements, 5.05 to 15.03 mm, f/2.85 to 5.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (13.5, 4.11, 4.28, 1.001132),
    2: (4.16, 2.88, 10.24, 1.002718),
    3: (0.8, 2.11, 16.97, 1.002788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000367661, -1.62836e-06, 4.29338e-08, -3.49687e-10),
    11: (0.0, 0.000578942, 6.97475e-05, -1.16748e-05, 7.07112e-07),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-30.405, 1.3, 1.72874),  # 1
        (5.5, 1.08, None),
        (7.258, 1.8, 1.847),
        (13.0, d4, None),
        (6.388, 2.2, 1.697),  # 5
        (-16.855, 1.95, None),
        (-5.458, 1.0, 1.846659),
        (-57.388, 0.8, None),
        (0.0, d9, None),
        (11.34, 1.5, 1.583126),  # 10
        (-15.429, d11, None),
        (13.732, 1.5, 1.487),
        (0.0, 0.2, None),
        (0.0, 3.0, 1.51633),
        (0.0, d15, None),  # 15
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
