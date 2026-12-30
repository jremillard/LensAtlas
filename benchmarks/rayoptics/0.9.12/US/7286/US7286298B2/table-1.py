"""Zoom lens, 11 elements, 8.12 to 53.51 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.41  # no value depends on it

POSITIONS = {  # d3, d10, d17, d19, d23
    1: (0.5, 24.361, 5.351, 4.992, 1.0393),
    2: (14.258, 10.603, 8.812, 6.766, 1.03372),
    3: (22.661, 2.2, 23.67, 3.673, 1.0108),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.5838e-05, 1.2695e-06, -2.9413e-08, 6.0506e-10),
    16: (0.0, -0.00026, -7.2e-06, -3.8e-07, 1.2e-08),
    17: (0.0, 4.6e-05, -1.9159e-06, -9.3718e-09, -9.6597e-09),
    18: (0.0, -0.0001147, -1.3649e-06, 2.291e-08, -1.6758e-09),
    19: (0.0, -0.00011417, -6.2587e-07, -2.0822e-08, -8.8249e-10),
}  # fmt: skip


def rows(d3, d10, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (28.247, 1.2, 1.84666),  # 1
        (18.76, 4.98, 1.66672),
        (260.29, d3, None),
        (59.8, 1.0, 1.72916),
        (7.788, 4.03, None),  # 5
        (-52.375, 0.05, 1.50706),
        (-69.979, 0.8, 1.72916),
        (28.667, 0.2, None),
        (15.2, 1.86, 1.84666),
        (52.331, d10, None),  # 10
        (12.757, 1.59, 1.72916),
        (488.822, 0.49, None),
        (7.558, 2.4, 1.62299),
        (-62.278, 0.89, 1.69895),
        (6.086, 1.74, None),  # 15
        (13.0, 1.0, 1.525),
        (14.44, d17, None),
        (12.847, 2.12, 1.525),
        (112.339, d19, None),
        (0.0, 1.35, 1.5488),  # 20
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d23, None),  # 23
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
