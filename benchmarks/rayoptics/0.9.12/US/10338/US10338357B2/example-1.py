"""Zoom lens, 17 elements, 93.38 to 138.92 mm, f/4.64 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d21, d25, d28, d31
    1: (3.166, 34.072, 28.995, 38.517152),
    2: (35.238, 2.0, 3.499, 64.011041),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -1.1991e-06, 6.97302e-10, -8.64409e-13),
}  # fmt: skip


def rows(d21, d25, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.0, 1.7725),  # 1
        (38.0487, 4.926, 1.84666),
        (92.6329, 4.033, None),
        (-79.597, 1.0, 1.804),
        (-1847.4278, 1.571, None),  # 5
        (439.1344, 4.55, 1.603),
        (-79.0578, 0.2, None),
        (70.0266, 4.476, 1.59319),
        (-1174.3767, 0.924, None),
        (30.2852, 5.401, 1.5168),  # 10
        (80.2486, 7.041, None),
        (89.7685, 1.0, 1.801),
        (26.2728, 26.134, None),
        (38.2542, 3.107, 1.71999),
        (74.6638, 2.363, None),  # 15
        (-63.753, 1.0, 1.78472),
        (-218.9616, 1.761, None),
        (0.0, 1.494, None),
        (99.6511, 4.239, 1.743),
        (-52.5406, 1.0, 1.80518),  # 20
        (-90.0254, d21, None),
        (-65.1159, 1.0, 1.8061),
        (74.9909, 1.59, None),
        (-145.6105, 8.5, 1.84666),
        (-51.3339, d25, None),  # 25
        (91.8683, 1.0, 1.84666),
        (38.8688, 8.0, 1.734),
        (-73.0564, d28, None),
        (-51.7878, 1.0, 1.8061),
        (34.9316, 6.503, 1.84666),  # 30
        (-2161.1855, d31, None),  # 31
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
print(json.dumps(out))
