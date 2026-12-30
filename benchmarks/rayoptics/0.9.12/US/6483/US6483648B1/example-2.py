"""Zoom lens, 12 elements, 14.36 to 140.499 mm, f/3.58 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d23
    1: (1.2, 23.4, 1.389, 21.085, 34.47244),
    2: (21.663, 8.012, 11.694, 13.246, 47.673679),
    3: (35.0, 1.122, 41.595, 0.1, 48.939911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.2942e-05, 3.8064e-09, 1.2125e-10, 0.0),
    8: (0.0, -1.0616e-05, -7.6137e-08, -6.0911e-10, 9.2537e-12),
    15: (0.0, -2.6708e-05, -1.8778e-08, 2.8164e-10, -2.7393e-12),
    22: (0.0, 2.9174e-06, -5.7765e-08, 2.4722e-10, -1.26781e-13),
    23: (0.0, 1.4258e-05, -5.4401e-08, 1.996e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (94.952, 1.5, 1.84666),  # 1
        (48.267, 8.6, 1.60311),
        (-472.579, 0.177, None),
        (41.087, 5.0, 1.497),
        (191.554, d5, None),  # 5
        (162.811, 0.85, 1.801),
        (16.166, 5.378, None),
        (-30.36, 0.85, 1.70154),
        (20.369, 0.1, None),
        (21.075, 4.7, 1.84666),  # 10
        (-25.65, 0.622, None),
        (-19.42, 0.75, 1.741),
        (102.719, d13, None),
        (0.0, 0.85, None),
        (21.768, 3.75, 1.48749),  # 15
        (-29.026, d16, None),
        (-50.167, 0.8, 1.7725),
        (227.025, d18, None),
        (40.619, 4.98, 1.497),
        (-26.501, 0.7, 1.80518),  # 20
        (-95.736, 0.142, None),
        (80.181, 3.39, 1.60311),
        (-46.877, d23, None),  # 23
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
