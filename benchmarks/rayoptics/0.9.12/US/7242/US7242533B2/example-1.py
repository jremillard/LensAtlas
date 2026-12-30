"""Zoom lens, 7 elements, 16.99 to 50.23 mm, f/3.51 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.85  # no value depends on it

POSITIONS = {  # d6, d15
    1: (42.0, 28.95),
    2: (17.72, 40.31),
    3: (1.0, 63.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (3.295, 4.3236e-05, -1.7248e-07, 2.1616e-10),
    4: (-0.287, 3.1576e-05, -2.0111e-07, -4.2705e-10),
    15: (-0.36, 6.7369e-05, 1.8175e-07, 8.3343e-10),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (105.666, 2.2, 1.58913),  # 1
        (15.384, 4.09, None),
        (36.862, 2.4, 1.52542),
        (15.84, 5.67, None),
        (22.47, 3.74, 1.6727),  # 5
        (48.57, d6, None),
        (0.0, 1.0, None),
        (24.102, 4.3, 1.65844),
        (0.0, 5.92, None),
        (-33.714, 1.94, 1.76182),  # 10
        (99.929, 0.3, None),
        (20.32, 4.08, 1.48749),
        (-39.677, 4.7, None),
        (-58.904, 2.5, 1.52542),
        (-62.01, d15, None),  # 15
        (0.0, 0.62, 1.51633),
        (0.0, 1.21, None),
        (0.0, 0.45, 1.542),
        (0.0, 2.8, 1.54424),
        (0.0, 0.15, None),  # 20
        (0.0, 0.76, 1.5231),
        (0.0, 1.06, None),  # 22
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
