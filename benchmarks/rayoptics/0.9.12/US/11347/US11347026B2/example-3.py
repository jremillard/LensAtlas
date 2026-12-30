"""Projection zoom lens with an image inside, 20 elements, 8.42 to 8.39 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.42  # no value depends on it

POSITIONS = {  # d13, d15, d19, d21
    1: (8.523, 52.774, 32.906, 6.697),
    2: (9.015, 52.956, 32.2, 6.73),
    3: (8.038, 52.594, 33.602, 6.666),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.23482e-05, -2.84117e-08, 3.8426e-11, -2.47414e-14, 0.0),
    4: (-0.584328, -4.57376e-05, 1.85652e-07, -6.68736e-10, 2.49098e-13, 0.0),
    14: (0.0, -2.80744e-06, -3.10707e-10, -1.83015e-12, 1.45035e-15, -1.30506e-18),
    16: (0.0, -4.24838e-05, 7.20396e-08, -1.15539e-10, 1.40383e-13, 0.0),
    17: (-0.428203, -8.67428e-05, 3.23464e-08, 1.17289e-10, -8.48144e-13, 0.0),
}  # fmt: skip


def rows(d13, d15, d19, d21):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (56.3554, 4.0, 1.6779),  # 1
        (31.205, 7.1, None),
        (78.5644, 3.5, 1.58313),
        (13.4435, 24.2, None),
        (-16.7984, 1.5, 1.84666),  # 5
        (71.6405, 5.0, 1.59349),
        (-13.7363, 0.5, None),
        (66.1095, 6.5, 1.59349),
        (-18.666, 1.4, 1.84666),
        (71.4182, 6.5, 1.59349),  # 10
        (-31.0369, 22.0, None),
        (93.2048, 8.5, 1.80809),
        (-163.9735, d13, None),
        (36.283, 10.0, 1.90366),
        (100.7872, d15, None),  # 15
        (77.6926, 3.0, 1.58313),
        (14.1781, 16.6, None),
        (-314.3393, 7.5, 1.83481),
        (-35.8417, d19, None),
        (46.3412, 5.5, 1.48749),  # 20
        (-153.2806, d21, None),
        (551.6416, 1.5, 1.48749),
        (27.3601, 4.8, 1.80809),
        (69.1086, 12.9, None),
        (0.0, 8.0, None),  # 25
        (-218.1221, 1.5, 1.84666),
        (29.2867, 6.0, 1.48749),
        (-27.3685, 3.5, None),
        (-18.4841, 1.5, 1.90366),
        (86.6773, 6.5, 1.51633),  # 30
        (-28.7807, 0.5, None),
        (369.8007, 9.5, 1.43875),
        (-25.2545, 3.8, None),
        (62.2259, 5.8, 1.7725),
        (0.0, 8.06, None),  # 35
        (0.0, 38.7, 1.5168),
        (0.0, 19.5, 1.84139),
        (0.0, 5.85, None),
        (0.0, -0.0036, None),  # 39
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
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
