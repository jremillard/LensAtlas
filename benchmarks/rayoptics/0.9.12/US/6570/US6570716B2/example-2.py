"""Zoom lens, 8 elements, 29.02 to 101.537 mm, f/5.79 to 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.16, 6.81),
    2: (5.6, 32.12),
    3: (1.63, 78.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.33247e-05, 8.59472e-07, -7.19877e-10, 2.18915e-11),
    8: (0.0, 3.68786e-05, 1.03343e-06, -1.38753e-08, 2.41611e-10),
    10: (25.751, 6.86747e-05, 1.28731e-07, 1.71962e-09, 3.38838e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-17.894, 1.5, 1.804),  # 1
        (9.602, 4.59, 1.70154),
        (-140.027, 0.2, None),
        (15.781, 1.3, 1.69895),
        (10.298, 3.87, 1.48749),  # 5
        (-118.734, 1.62, None),
        (25.046, 3.31, 1.58313),
        (-22.365, 1.0, None),
        (0.0, d9, None),
        (-65.208, 1.8, 1.52542),  # 10
        (-72.294, 0.6, None),
        (-72.294, 2.7, 1.64769),
        (-27.718, 3.8, None),
        (-10.612, 1.52, 1.741),
        (-104.259, d15, None),  # 15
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
