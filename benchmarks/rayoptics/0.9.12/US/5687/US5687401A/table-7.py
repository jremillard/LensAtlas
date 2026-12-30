"""Zoom lens, 8 elements, 39.145 to 130.957 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (1.136, 13.169, 23.065, 7.0),
    2: (18.988, 2.331, 11.356, 26.0),
    3: (33.535, 1.472, 1.403, 56.773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (60.216, -0.0002559, 1.365e-06, -2.83e-08, 1.474e-10),
    11: (-63.083, -6.491e-05, 3.035e-08, 3.669e-09, -7.123e-11),
    13: (-0.037, 9.061e-08, 7.695e-08, -3.14e-09, 5.07e-11),
    15: (2.644, -3.587e-06, 1.172e-08, 4.297e-11, 4.252e-13),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.624, 1.1, 1.84083),  # 1
        (23.268, 1.08, None),
        (23.485, 5.0, 1.55021),
        (120.647, d4, None),
        (135.809, 0.8, 1.834),  # 5
        (14.218, 0.173, None),
        (14.413, 3.592, 1.80737),
        (43.397, d8, None),
        (0.0, 4.934, None),
        (-59.965, 2.484, 1.80047),  # 10
        (39.943, 0.1, None),
        (46.659, 7.02, 1.64039),
        (-13.079, d13, None),
        (-73.476, 3.682, 1.84666),
        (-30.766, 2.582, None),  # 15
        (-18.124, 1.5, 1.74428),
        (128.895, d17, None),  # 17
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
