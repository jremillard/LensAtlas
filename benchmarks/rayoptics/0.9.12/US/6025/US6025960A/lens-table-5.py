"""Zoom lens, 8 elements, 28 to 96.9 mm, f/4.7 to 10.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (2.5, 10.6438, 5.848163),
    2: (8.7997, 5.0388, 23.484018),
    3: (12.9234, 1.5, 55.874004),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.2069, 0.00015292, 7.0801e-07, 1.7439e-09),
    13: (-0.9265, 2.7087e-05, 3.0339e-07, -1.842e-10),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-105.9614, 1.5, 1.834),  # 1
        (105.9614, 0.2, None),
        (18.3149, 3.0096, 1.48749),
        (-110.8653, d4, None),
        (-13.8794, 1.2, 1.65844),  # 5
        (42.4731, 0.3, None),
        (17.9366, 2.495, 1.69895),
        (0.0, 0.8, None),
        (0.0, 1.8, None),
        (17.4325, 1.2, 1.78472),  # 10
        (9.8817, 3.6732, 1.58913),
        (-17.3047, d12, None),
        (-14.0821, 3.1454, 1.69895),
        (-11.6355, 1.682, None),
        (-10.3579, 1.4, 1.64),  # 15
        (96.5907, d16, None),  # 16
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
