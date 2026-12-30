"""Zoom lens, 12 elements, 5.51 to 49.982 mm, f/1.85 to 2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d24
    1: (0.9, 17.239, 7.357, 1.6, 2.494),
    2: (12.305, 5.834, 3.239, 5.718, 2.494),
    3: (17.339, 0.8, 7.341, 1.616, 2.494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-1.0601, 2.6029e-06, -9.0498e-07, 6.3474e-08, -6.2466e-10),
    15: (0.5676, -7.1573e-05, 1.6061e-06, -4.2143e-08, 5.1743e-10),
    16: (0.0, 9.7327e-05, 3.536e-07, 0.0, 0.0),
    19: (-0.6164, 0.00011407, 1.0888e-06, 4.485e-08, 2.6525e-10),
    20: (0.0, -8.4437e-06, 1.8646e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (49.4288, 0.8, 1.92286),  # 1
        (23.5646, 2.8, 1.755),
        (584.7989, 0.2, None),
        (23.4506, 1.84, 1.8042),
        (86.9721, d5, None),  # 5
        (86.9721, 0.4, 1.835),
        (8.8702, 1.7, None),
        (-9.8573, 0.4, 1.835),
        (9.806, 1.98, 1.92286),
        (-169.7152, d10, None),  # 10
        (0.0, 1.7, None),
        (21.7655, 4.8, 1.6935),
        (-6.8222, 0.6, 1.834),
        (-36.8849, d14, None),
        (18.4649, 2.72, 1.48749),  # 15
        (-14.092, d16, None),
        (182.3135, 0.5, 1.755),
        (12.3758, 1.872, None),
        (11.1111, 3.45, 1.744),
        (-19.1626, 1.24, None),  # 20
        (-10.7316, 0.5, 1.92286),
        (-37.262, 5.842, None),
        (0.0, 2.05, 1.5168),
        (0.0, d24, None),  # 24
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
