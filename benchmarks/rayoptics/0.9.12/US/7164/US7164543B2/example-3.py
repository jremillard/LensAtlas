"""Zoom lens, 10 elements, 5.943 to 16.81 mm, f/2.78 to 4.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d14, d18, d26
    1: (13.43483, 1.20001, 3.56874, 0.621597),
    2: (6.14406, 7.56362, 4.49591, 0.621537),
    3: (1.19996, 1.20001, 15.80361, 0.621154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.8297, -0.00016461, -3.5276e-06, 1.9733e-07, -8.9918e-09),
    9: (0.0068, -0.00035269, -3.5783e-06, -1.6894e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (18.7658, 0.8, 1.883),  # 1
        (5.9781, 1.6, None),
        (0.0, 7.5, 1.883),
        (0.0, 0.3, None),
        (-28.6229, 0.8, 1.883),  # 5
        (17.6839, 1.6, 1.79491),
        (-22.1275, d7, None),
        (0.0, 0.0, None),
        (6.3864, 2.0, 1.58913),
        (315.2868, 0.6, None),  # 10
        (12.6168, 1.17, 1.84666),
        (5.7705, 0.8, None),
        (38.2216, 1.3, 1.6968),
        (-24.8002, d14, None),
        (11.05, 1.3, 1.497),  # 15
        (25.1658, 0.2, None),
        (10.0164, 2.5, 1.84666),
        (6.9123, d18, None),
        (11.0455, 0.8, 1.883),
        (7.3828, 2.0, None),  # 20
        (16.0651, 1.7, 1.6968),
        (-23.387, 0.5, None),
        (0.0, 1.66, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
