"""Zoom lens for a video or digital camera, 13 elements, 4.4 to 47 mm, f/3.5 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d13, d22, d24, d28
    1: (0.5, 48.35, 2.0, 8.89, -0.0046),
    2: (9.81, 15.93, 3.1, 17.2, -0.0017),
    3: (22.14, 3.5, 3.87, 31.19, -0.0151),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.063613, 2.5065e-05, -4.9012e-08, 1.0337e-08, -2.901e-10),
}  # fmt: skip


def rows(d5, d13, d22, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (67.399, 1.2, 1.80518),  # 1
        (36.304, 5.2, 1.72916),
        (318.79, 0.2, None),
        (35.552, 2.6, 1.60311),
        (95.428, d5, None),  # 5
        (50.592, 0.6, 1.804),
        (8.62, 4.5, None),
        (52.695, 0.6, 1.7725),
        (18.312, 2.0, None),
        (-68.365, 0.6, 1.7725),  # 10
        (22.129, 1.0, None),
        (18.378, 2.7, 1.84666),
        (-2627.046, d13, None),
        (17.651, 2.5, 1.69359),
        (-56.058, 0.2, None),  # 15
        (12.23, 3.6, 1.6968),
        (-20.162, 0.6, 1.834),
        (12.396, 1.5, None),
        (25.636, 1.0, 1.80518),
        (11.575, 1.0, None),  # 20
        (87.104, 2.0, 1.48749),
        (-17.535, d22, None),
        (24.386, 1.8, 1.48749),
        (180.879, d24, None),
        (0.0, 1.75, 1.5488),  # 25
        (0.0, 0.2, None),
        (0.0, 1.75, 1.51633),
        (0.0, d28, None),  # 28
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
