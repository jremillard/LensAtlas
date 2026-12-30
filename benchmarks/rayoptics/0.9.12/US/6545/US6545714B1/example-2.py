"""Zoom lens, 7 elements, 9.04 to 26.93 mm, f/2.8 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d17
    1: (1.1531, 19.6098, 13.4153, 2.4188, 2.0, 14.92112),
    2: (10.2583, 7.4221, 9.2369, 3.9308, 4.0, 15.916316),
    3: (21.9662, 2.5, 2.0, 8.618, 14.2771, 8.882042),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00017594, -1.5213e-06, -1.7058e-08, -1.5577e-10),
    14: (0.0, -0.00010902, 5.7701e-08, -1.0359e-10, 6.0403e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (41.1141, 4.7904, 1.49216),  # 1
        (-664.4147, d2, None),
        (32.3483, 1.6, 1.49216),
        (10.4358, 8.7931, None),
        (-24.1092, 2.0, 1.49216),  # 5
        (20.2995, 1.4357, None),
        (17.0475, 2.0, 1.58423),
        (41.4263, d8, None),
        (0.0, d9, None),
        (8.5729, 5.4175, 1.49216),  # 10
        (-16.694, 0.15, None),
        (-29.1412, 0.98, 1.58423),
        (9.3322, d13, None),
        (14.542, 3.5252, 1.49216),
        (-22.7125, d15, None),  # 15
        (0.0, 0.8, 1.48749),
        (0.0, d17, None),  # 17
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
