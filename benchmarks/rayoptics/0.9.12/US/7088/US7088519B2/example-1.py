"""Zoom lens, 7 elements, 5.04 to 16.71 mm, f/2.806 to 5.236. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (17.17, 4.75, 0.96, 0.8),
    2: (3.06, 14.45, 1.77, 0.8),
    3: (14.98, 5.15, 1.09, 0.8),
    4: (2.53, 16.27, 1.58, 0.8),
    5: (13.77, 5.43, 1.17, 0.8),
    6: (2.24, 17.49, 1.39, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.025, 0.0016193, -1.7072e-05, 2.7036e-07, -2.1682e-09),
    7: (-87.4358, -9.317e-05, 3.5007e-05, -3.9125e-06, 2.7023e-07),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (118.1976, 1.4, 1.8061),  # 1
        (4.7668, 1.45, None),
        (7.9031, 2.2, 1.84666),
        (23.363, d4, None),
        (0.0, 0.2, None),  # 5
        (8.0388, 1.5, 1.58313),
        (-29.611, 0.2, None),
        (5.7475, 1.8, 1.744),
        (23.4773, 0.8, 1.84666),
        (3.9181, 0.8, None),  # 10
        (-25.1787, 1.1, 1.834),
        (-14.5297, d12, None),
        (19.9439, 1.9, 1.755),
        (-33.2754, d14, None),
        (0.0, 1.65, 1.54437),  # 15
        (0.0, 0.49, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
