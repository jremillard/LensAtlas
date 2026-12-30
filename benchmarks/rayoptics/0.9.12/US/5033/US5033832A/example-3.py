"""Zoom lens, 12 elements, 28.9 to 78.01 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.1, 11.05, 8.55),
    2: (8.64, 5.41, 26.18),
    3: (12.87, 2.29, 48.11),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -6.8111756e-05, -5.7017969e-08, 1.3544071e-09),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (30.0, 1.72, None),
        (32.292, 5.83, 1.6968),
        (-46.739, 0.1, None),
        (91.788, 2.6, 1.6968),  # 5
        (-126.0, d6, None),
        (-23.649, 1.2, 1.83481),
        (10.441, 4.02, 1.80518),
        (537.627, 0.95, None),
        (-28.796, 1.5, 1.76182),  # 10
        (-35.614, 1.54, None),
        (15.559, 6.21, 1.48749),
        (-10.828, 1.35, 1.80518),
        (-43.306, 0.56, None),
        (-500.0, 2.3, 1.73101),  # 15
        (-16.169, d16, None),
        (-63.782, 3.1, 1.80518),
        (-22.615, 1.73, None),
        (-37.515, 1.3, 1.834),
        (612.885, 3.73, None),  # 20
        (-12.921, 1.4, 1.7725),
        (-113.145, d22, None),  # 22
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
