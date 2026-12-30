"""Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d18
    1: (40.56, 1.3, 36.993222),
    2: (17.8, 8.32, 36.993411),
    3: (2.0, 17.48, 36.987005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.0867e-06, 3.8254e-09, -7.569e-12, 1.1202e-14),
}  # fmt: skip


def rows(d7, d15, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (63.008, 2.0, 1.834),  # 1
        (25.021, 8.47, None),
        (657.128, 0.2, 1.58921),
        (657.128, 1.9, 1.7725),
        (82.683, 0.1, None),  # 5
        (35.27, 5.07, 1.80518),
        (80.294, d7, None),
        (33.498, 3.91, 1.7725),
        (-380.69, 2.7, None),
        (25.346, 3.44, 1.7725),  # 10
        (107.426, 0.96, None),
        (-171.983, 6.86, 1.80518),
        (17.562, 4.49, None),
        (155.604, 2.61, 1.58144),
        (-37.313, d15, None),  # 15
        (-98.218, 1.81, 1.6727),
        (-55.574, 1.5, 1.6968),
        (-135.135, d18, None),  # 18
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
