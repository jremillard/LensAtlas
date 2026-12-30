"""Zoom lens, 10 elements, 21.5 to 34.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (23.84, 39.54),
    2: (1.84, 52.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.088e-05, 1.798e-08, 3.644e-11, 2.63e-13),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (84.326, 2.4, 1.79668),  # 1
        (20.368, 4.35, None),
        (31.281, 2.0, 1.49823),
        (21.508, 4.0, None),
        (61.688, 2.0, 1.79668),  # 5
        (26.543, 5.64, None),
        (33.66, 3.0, 1.72825),
        (312.886, d8, None),
        (64.509, 1.8, 1.6727),
        (-92.241, 1.0, None),  # 10
        (0.0, 2.0, None),
        (29.037, 4.5, 1.6223),
        (-19.72, 4.5, 1.79886),
        (-61.925, 2.11, None),
        (-44.877, 7.0, 1.80518),  # 15
        (27.045, 2.0, None),
        (-62.708, 3.5, 1.50137),
        (-20.201, 0.4, None),
        (-135.756, 2.8, 1.62299),
        (-29.338, d20, None),  # 20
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
print(json.dumps(out))
