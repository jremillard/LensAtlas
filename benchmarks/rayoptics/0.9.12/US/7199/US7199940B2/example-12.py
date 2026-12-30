"""Zoom lens, 16 elements, 7.31 to 74.15 mm, f/2.76 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25, d32
    1: (2.8, 22.0612, 11.1574, 5.1608, 1.01218),
    2: (29.9959, 8.0154, 2.3439, 20.8305, 1.011035),
    3: (48.5802, 2.5, 0.5379, 35.494, 1.005407),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (1.5525, 4.2527e-05, -1.4947e-07, 4.4089e-09, -4.6296e-11),
}  # fmt: skip


def rows(d5, d13, d20, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (122.6426, 2.0, 1.84666),  # 1
        (67.7364, 7.6, 1.6516),
        (-1028.7917, 0.16, None),
        (45.8473, 5.76, 1.49782),
        (109.9865, d5, None),  # 5
        (65.9247, 1.2, 1.83481),
        (10.9822, 5.0, None),
        (-42.7356, 1.27, 1.804),
        (18.4559, 0.53, None),
        (16.2393, 4.32, 1.84666),  # 10
        (-30.7004, 0.54, None),
        (-20.4028, 0.8, 1.804),
        (99.2103, d13, None),
        (0.0, 0.8, None),
        (26.0353, 0.88, 1.8061),  # 15
        (14.9176, 3.2, 1.49782),
        (-39.3491, 1.0, None),
        (19.7164, 3.19, 1.48749),
        (-16.7642, 1.5, 1.58313),
        (40.0882, d20, None),  # 20
        (23.2974, 4.05, 1.58913),
        (-36.4868, 0.1, None),
        (14.9843, 2.84, 1.70154),
        (-383.8313, 0.8, 1.72825),
        (10.2279, d25, None),  # 25
        (26.1278, 2.5, 1.757),
        (-500.0, 1.2, 1.84666),
        (95.9573, 5.7863, None),
        (0.0, 1.72, 1.54437),
        (0.0, 0.96, None),  # 30
        (0.0, 0.5, 1.5168),
        (0.0, d32, None),  # 32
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
