"""Projection zoom lens with an image inside, 21 elements, 8.79 to 8.61 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 0.43  # no value depends on it

POSITIONS = {  # d13, d21, d23, d26, d37
    1: (6.601, 6.747, 16.637, 12.83, 6.0),
    2: (7.102, 4.664, 18.522, 12.527, 6.0),
    3: (6.062, 9.469, 14.036, 13.246, 6.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.80218e-05, -1.57241e-08, 1.99178e-11, -9.50319e-15),
    4: (-0.49769, -2.55125e-05, 9.10791e-08, -2.80591e-10, 4.55201e-14),
    14: (-0.385022, -2.0758e-06, 4.50039e-11, -2.70885e-13, -1.45048e-16),
    16: (0.0, -1.10911e-05, -9.13527e-10, 1.28598e-10, -2.37027e-13),
    17: (0.0, -6.7761e-05, 1.09408e-07, -1.50355e-10, -9.20233e-14),
    36: (0.0, -1.67195e-06, -1.1073e-10, -6.42328e-13, 0.0),
}  # fmt: skip


def rows(d13, d21, d23, d26, d37):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (67.2868, 4.0, 1.60311),  # 1
        (31.7363, 6.1984, None),
        (66.6012, 3.5, 1.58313),
        (16.0905, 24.157, None),
        (-21.6111, 2.0, 1.84666),  # 5
        (46.314, 6.0, 1.618),
        (-18.229, 0.5, None),
        (100.191, 6.0, 1.618),
        (-18.0, 1.2, 1.84666),
        (76.7482, 6.0, 1.618),  # 10
        (-25.3834, 24.3094, None),
        (84.7006, 7.8, 1.89286),
        (-299.7774, d13, None),
        (34.3078, 10.0, 1.90366),
        (108.5053, 38.9335, None),  # 15
        (-45.8444, 2.3, 1.58313),
        (20.8392, 21.3611, None),
        (-54.7334, 7.0, 1.7495),
        (-34.2084, 0.5, None),
        (100.0195, 7.0, 1.744),  # 20
        (-155.0659, d21, None),
        (51.7842, 6.0, 1.48749),
        (468.1203, d23, None),
        (-75.0184, 1.5, 1.51633),
        (27.5377, 5.0, 1.85478),  # 25
        (-508.4876, d26, None),
        (0.0, 4.8492, None),
        (-30.1359, 1.2, 1.84666),
        (36.7551, 6.0, 1.48749),
        (-18.4139, 3.1618, None),  # 30
        (-18.2204, 1.2, 1.84666),
        (88.8761, 6.5, 1.48749),
        (-25.5109, 0.5, None),
        (58.4978, 6.2486, 1.43875),
        (-46.6421, 21.3852, None),  # 35
        (159.9421, 6.8, 1.90366),
        (-68.9764, d37, None),
        (0.0, 38.5, 1.51633),
        (0.0, 19.5, 1.84139),
        (0.0, 7.0054, None),  # 40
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
