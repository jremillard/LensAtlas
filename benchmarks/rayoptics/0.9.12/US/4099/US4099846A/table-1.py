"""Zoom lens, 10 elements, 1 to 1.446 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d20
    1: (0.847, 1.51851),
    2: (0.518, 1.658704),
    3: (0.0999, 1.916242),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.0083, 0.00048),
    20: (0.0, 0.06, -0.02),
}  # fmt: skip


def rows(d9, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (3.2115, 0.095, 1.72342),  # 1
        (1.1852, 0.5181, None),
        (-15.4421, 0.3173, 1.61293),
        (-3.0004, 0.1322, None),
        (-6.8545, 0.0826, 1.7725),  # 5
        (0.9439, 0.1545, 1.71736),
        (1.2252, 0.2483, None),
        (1.4981, 0.1735, 1.64769),
        (7.7341, d9, None),
        (6.7011, 0.1025, 1.60729),  # 10
        (-2.7381, 0.0041, None),
        (1.0158, 0.1917, 1.60311),
        (2.2543, 0.2045, None),
        (0.0, 0.062, None),
        (1.3796, 0.2087, 1.60311),  # 15
        (-8.3856, 0.0574, None),
        (-1.4125, 0.062, 1.80518),
        (1.0237, 0.0946, None),
        (10.33, 0.203, 1.70154),
        (-0.9233, d20, None),  # 20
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
