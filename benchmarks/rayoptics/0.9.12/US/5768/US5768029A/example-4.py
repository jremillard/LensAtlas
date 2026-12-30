"""Zoom lens, 11 elements, 25.4 to 106.9 mm, f/4.5 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18, d22
    1: (1.0, 21.2889, 5.9891, 34.854),
    2: (13.9486, 9.6535, 2.6387, 49.843),
    3: (30.7176, 1.5, 1.0, 61.773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 8.3634e-06, 1.1592e-08, 6.8945e-11, 4.7517e-13),
    21: (0.0, -5.2001e-05, -1.5982e-07, 4.3993e-11, -1.5466e-14),
}  # fmt: skip


def rows(d5, d11, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (247.0706, 2.4, 1.80518),  # 1
        (74.0393, 4.216, 1.48749),
        (-184.0125, 0.2, None),
        (49.0559, 3.154, 1.72916),
        (166.3259, d5, None),  # 5
        (407.8742, 1.5, 1.7725),
        (16.0577, 5.394, None),
        (-28.1958, 1.2, 1.7725),
        (54.9009, 0.2, None),
        (37.5539, 2.873, 1.84666),  # 10
        (-78.6995, d11, None),
        (0.0, 0.8, None),
        (38.1316, 2.511, 1.56016),
        (-103.8484, 0.2, None),
        (22.4272, 2.68, 1.48749),  # 15
        (431.8811, 2.118, None),
        (-26.4421, 1.2, 1.80518),
        (-192.5764, d18, None),
        (31.9279, 3.431, 1.60311),
        (-36.801, 7.027, None),  # 20
        (0.0, 1.212, 1.79952),
        (43.9262, d22, None),  # 22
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
