"""Zoom lens, 10 elements, 29.06 to 78.21 mm, f/3.25 to 7.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (10.08, 9.83, 7.991363),
    2: (4.89, 5.6, 22.30087),
    3: (0.6, 3.2, 42.96975),
}

ASPHERES = {  # surface: K, A4, A6
    10: (5.86073, 3.01532e-05, 2.26674e-07),
    14: (1.89614, 5.96754e-05, 4.36089e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-45.277, 1.0, 1.7725),  # 1
        (80.47, 0.2, None),
        (31.031, 1.0, 1.8061),
        (15.493, 1.5, None),
        (18.361, 5.0, 1.6727),  # 5
        (97.232, d6, None),
        (23.297, 3.5, 1.58913),
        (-216.174, 0.3, None),
        (26.423, 1.5, 1.492),
        (31.46, 1.0, None),  # 10
        (80.61, 1.2, 1.72825),
        (15.648, 7.0, 1.51633),
        (-19.76, d13, None),
        (-34.314, 1.5, 1.492),
        (-38.206, 1.26, None),  # 15
        (-1109.687, 5.0, 1.76182),
        (-36.272, 3.4, None),
        (-11.768, 1.2, 1.7725),
        (851.804, d19, None),  # 19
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
