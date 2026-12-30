"""Zoom lens, 10 elements, 2.9 to 62.6 mm, f/1.85 to 3.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21
    1: (0.66, 17.33, 8.04, 2.790936),
    2: (12.88, 5.12, 4.06, 6.767429),
    3: (16.32, 1.67, 9.53, 1.31979),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-2.92179, 0.000652549, -1.76137e-05, -4.33757e-07, 6.90403e-08, -2.47029e-09),
    14: (-3.04183, 0.000315051, -3.07169e-05, 1.08332e-06, 1.98508e-10, -1.45553e-09),
}  # fmt: skip


def rows(d5, d11, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (33.919, 0.99, 1.84666),  # 1
        (17.942, 3.5, 1.603112),
        (-231.623, 0.15, None),
        (16.517, 2.35, 1.696797),
        (43.914, d5, None),  # 5
        (15.625, 0.65, 1.806098),
        (4.24, 1.88, None),
        (-6.711, 0.6, 1.693501),
        (7.324, 0.9, None),
        (9.525, 1.5, 1.92286),  # 10
        (45.801, d11, None),
        (0.0, 0.8, None),
        (7.502, 3.5, 1.583126),
        (-21.532, 0.13, None),
        (8.972, 0.6, 1.84666),  # 15
        (5.927, d16, None),
        (9.19, 2.8, 1.51633),
        (-5.453, 0.55, 1.805181),
        (-10.112, 2.0, None),
        (0.0, 2.92, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
