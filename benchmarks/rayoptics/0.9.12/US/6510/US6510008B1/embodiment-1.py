"""Zoom lens for digital cameras, 10 elements, 7.3 to 21 mm, f/1.85 to 2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d18, d20
    1: (1.0, 15.72, 9.83, 2.46, 1.91, 1.0),
    2: (10.98, 5.74, 5.53, 5.27, 3.4, 1.0),
    3: (15.22, 1.5, 1.5, 7.38, 5.31, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (4.613, -0.000143478, -4.77173e-07, -8.6461e-08, 2.69691e-09, -4.11642e-11),
    17: (-2.084, 4.47376e-05, -2.66743e-06, 2.51847e-07, -1.35039e-08, 2.23343e-10),
}  # fmt: skip


def rows(d2, d7, d8, d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (28.851, 4.51, 1.48749),  # 1
        (271.369, d2, None),
        (28.012, 1.4, 1.84666),
        (8.741, 5.47, None),
        (-29.323, 1.0, 1.48749),  # 5
        (11.662, 3.67, 1.84666),
        (64.495, d7, None),
        (0.0, d8, None),
        (17.6, 3.52, 1.58913),
        (-42.139, 0.2, None),  # 10
        (11.049, 4.9, 1.7725),
        (132.927, 0.9, 1.84666),
        (7.51, d13, None),
        (10.059, 2.9, 1.7725),
        (29.0, 1.22, 1.62004),  # 15
        (8.738, 0.64, None),
        (10.354, 2.71, 1.58913),
        (-591.785, d18, None),
        (0.0, 3.5, 1.51633),
        (0.0, d20, None),  # 20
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
