"""Zoom lens, 10 elements, 18.2 to 43.61 mm, f/3.15 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.91  # no value depends on it

POSITIONS = {  # d4, d9, d14, d18
    1: (13.81, 2.18, 5.43, 3.39),
    2: (4.32, 2.16, 6.18, 10.16),
    3: (1.21, 2.13, 5.92, 17.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.50813e-06, -3.45539e-09, 2.01386e-10, 3.32928e-13),
    5: (0.0, -3.93427e-05, 1.54149e-07, -2.9591e-09, -5.34047e-13),
    11: (0.0, -8.13275e-05, -1.47658e-07, -1.23034e-08, 3.30991e-10),
    16: (0.0, -2.82144e-05, -5.96018e-07, 1.03961e-08, -1.86056e-10),
}  # fmt: skip


def rows(d4, d9, d14, d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-104.055, 1.8, 1.7725),  # 1
        (14.434, 4.34, None),
        (22.517, 2.46, 2.0196),
        (37.699, d4, None),
        (19.542, 3.63, 1.59201),  # 5
        (-36.742, 0.1, None),
        (23.476, 1.93, 1.55332),
        (-69.168, 0.8, 1.84666),
        (108.759, d9, None),
        (0.0, 2.0, None),  # 10
        (-30.284, 1.4, 1.73077),
        (14.52, 0.0, None),
        (14.622, 3.03, 1.55332),
        (-12.579, d14, None),
        (-28.953, 2.36, 1.80486),  # 15
        (-15.406, 3.46, None),
        (-9.066, 1.2, 1.804),
        (-96.285, d18, None),
        (-70.0, 3.2, 1.883),
        (-30.0, 0.1, None),  # 20
        (0.0, 2.36, 1.5168),
        (0.0, 1.1, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.48, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
