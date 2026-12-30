"""Zoom lens, 17 elements, 9.1 to 36 mm, f/2.04 to 2.599. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.0, 28.776, 12.684, 7.079, 1.5, 1.29),
    2: (18.485, 11.291, 10.109, 6.944, 4.21, 1.29),
    3: (28.276, 1.5, 1.5, 11.499, 8.264, 1.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.2364e-05, -1.4056e-08, -5.713e-11, 0.0),
    14: (0.0, -5.5129e-06, 6.5311e-09, 5.0873e-11, 6.355e-13),
    25: (0.0, -1.1733e-05, -6.9855e-10, -1.0064e-10, 2.3018e-13),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (58.8001, 2.5, 1.84666),  # 1
        (40.6745, 7.4149, 1.618),
        (143.8004, 0.15, None),
        (49.8669, 5.5102, 1.60311),
        (149.0443, d5, None),  # 5
        (94.2557, 1.9, 1.7725),
        (12.6362, 6.4931, None),
        (-58.7764, 1.2804, 1.68893),
        (33.0926, 2.9913, None),
        (68.397, 1.3, 1.48749),  # 10
        (24.101, 4.1942, 1.84666),
        (0.0, d12, None),
        (0.0, d13, None),
        (51.3225, 2.7711, 1.68893),
        (-90.324, 2.0186, None),  # 15
        (28.0506, 3.1787, 1.6935),
        (-2636.8632, 0.15, None),
        (39.1864, 1.1258, 1.80518),
        (19.3955, d19, None),
        (-12.9017, 1.1, 1.80518),  # 20
        (-80.1346, 3.2462, 1.618),
        (-16.4092, 0.15, None),
        (107.9466, 3.4803, 1.618),
        (-24.786, 0.15, None),
        (-1955.5129, 2.2026, 1.6935),  # 25
        (-56.6045, d26, None),
        (0.0, 24.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.57, 1.54771),
        (0.0, 1.0, None),  # 30
        (0.0, 0.8, 1.523),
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
