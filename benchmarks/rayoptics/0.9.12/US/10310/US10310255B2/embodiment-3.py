"""Zoom lens, 13 elements, 15.45 to 72.8 mm, f/2.06 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.77  # no value depends on it

POSITIONS = {  # d3, d9, d17, d20, d22, d24
    1: (1.2, 27.45, 3.05, 7.19, 5.26, 3.0),
    2: (10.04, 8.9, 9.4, 6.24, 2.29, 12.24),
    3: (30.01, 0.33, 11.55, 8.86, 2.16, 19.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -5.45965e-06, 7.87686e-09, 2.87553e-10, 0.0),
    11: (0.0, 2.17971e-05, 1.91839e-08, 0.0, 0.0),
    16: (0.0, 1.86223e-05, 9.60648e-09, 5.82734e-09, 0.0),
    18: (0.0, -7.38491e-06, 2.81808e-07, -2.65515e-09, 0.0),
    24: (0.0, -8.11999e-06, 5.23648e-08, -4.49597e-10, 1.7141e-12),
}  # fmt: skip


def rows(d3, d9, d17, d20, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (61.484, 1.2, 1.92286),  # 1
        (45.367, 4.7, 1.7725),
        (574.85, d3, None),
        (-1902.899, 1.0, 1.83481),
        (16.708, 7.17, None),  # 5
        (-35.279, 1.0, 1.72916),
        (455.193, 0.3, None),
        (40.206, 2.53, 1.92286),
        (445.086, d9, None),
        (16.787, 4.24, 1.7433),  # 10
        (281.262, 0.5, None),
        (13.02, 3.54, 1.48749),
        (33.472, 0.8, 1.84666),
        (10.658, 1.69, None),
        (36.72, 2.17, 1.55332),  # 15
        (-44.038, 1.2, None),
        (0.0, d17, None),
        (83.092, 0.8, 1.85135),
        (18.854, 1.02, 1.80809),
        (28.055, d20, None),  # 20
        (37.666, 3.73, 1.6968),
        (-41.799, d22, None),
        (-38.919, 1.3, 1.85135),
        (-734.572, d24, None),
        (0.0, 1.03, 1.51633),  # 25
        (0.0, 1.49, None),
        (0.0, 0.92, 1.51633),
        (0.0, 0.5, None),  # 28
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
