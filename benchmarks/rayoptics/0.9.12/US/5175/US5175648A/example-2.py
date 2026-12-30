"""Zoom lens, 10 elements, 29.1 to 78.25 mm, f/3.24 to 7.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (9.87, 9.33, 9.97),
    2: (5.28, 4.78, 25.46),
    3: (0.6, 2.5, 47.03),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.689371, -4.5584e-06, -3.06883e-08),
    10: (-43.5404, 6.762e-05, 3.10836e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-40.971, 1.0, 1.8044),  # 1
        (28.739, 1.0, None),
        (24.739, 1.5, 1.583),
        (24.806, 1.2, None),
        (27.668, 4.0, 1.64769),  # 5
        (-850.013, d6, None),
        (17.423, 3.0, 1.65844),
        (214.353, 1.5, None),
        (-27.09, 1.2, 1.492),
        (-54.139, 0.6, None),  # 10
        (177.605, 1.2, 1.78472),
        (22.837, 6.0, 1.51633),
        (-16.001, d13, None),
        (62.802, 3.5, 1.60342),
        (-21.661, 0.5, None),  # 15
        (-29.531, 1.0, 1.7725),
        (1253.265, 4.5, None),
        (-13.368, 1.0, 1.7725),
        (249.36, d19, None),  # 19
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
