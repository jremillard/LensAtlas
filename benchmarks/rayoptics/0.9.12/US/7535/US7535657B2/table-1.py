"""Zoom lens, 14 elements, 14.71 to 69.8725 mm, f/2.8501 to 5.0545. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.74  # no value depends on it

POSITIONS = {  # d2, d9, d16, d18, d20, d25
    1: (1.0, 36.851, 3.937, 6.037, 4.829, 2.0),
    2: (21.214, 13.343, 4.579, 5.394, 7.977, 9.935),
    3: (43.456, 1.366, 2.544, 7.43, 15.086, 21.801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.1092, -2.822e-05, -6.366e-08, 6.44e-11, -7.54e-13),
    10: (0.0, -2.071e-05, -2.457e-08, -3.06e-10, 2.03e-12),
    16: (0.2549, 3.84e-06, -2.542e-08, -2.74e-09, 2.67e-11),
    19: (0.0, 2.296e-05, -4.8e-07, 9.29e-09, -1.23e-10),
    20: (0.0, 6.366e-06, -6.296e-07, 1.12e-08, -1.35e-10),
}  # fmt: skip


def rows(d2, d9, d16, d18, d20, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (66.358, 5.185, 1.5891),  # 1
        (381.552, d2, None),
        (160.929, 1.7, 1.7725),
        (17.445, 6.091, None),
        (60.914, 1.7, 1.7725),  # 5
        (22.708, 0.2, 1.5361),
        (17.943, 4.984, None),
        (33.443, 5.0, 1.9229),
        (76.538, d9, None),
        (20.244, 0.2, 1.5146),  # 10
        (23.005, 4.555, 1.618),
        (-113.994, 4.441, None),
        (0.0, 3.0, None),
        (28.726, 1.2, 1.9037),
        (10.704, 5.5, 1.623),  # 15
        (-52.125, d16, None),
        (-1000.0, 1.0, 1.9037),
        (32.312, d18, None),
        (70.952, 2.525, 1.5831),
        (-45.105, d20, None),  # 20
        (-13.563, 1.2, 1.835),
        (-55.331, 1.839, 1.8467),
        (-32.446, 1.0, None),
        (61.394, 2.916, 1.9229),
        (-154.436, d25, None),  # 25
        (0.0, 2.01, 1.5523),
        (0.0, 2.1, None),
        (0.0, 0.5, 1.5567),
        (0.0, 1.0, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
