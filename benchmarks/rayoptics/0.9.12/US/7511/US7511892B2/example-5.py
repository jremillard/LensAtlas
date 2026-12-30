"""Magnifying endoscope objective, 11 elements, up to 3.13 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.062  # no value depends on it

POSITIONS = {  # object distance, d11, d14, d16
    1: (500.0, 0.08, 0.12, 5.04),
    2: (3.74, 0.08, 4.96, 0.2),
    3: (0.01, 4.92, 0.12, 0.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.176972, 0.175754, -1.55218, 0.827607),
}  # fmt: skip


def rows(d11, d14, d16):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (3.7989, 0.33, 1.88814),  # 1
        (0.726, 0.568, None),
        (0.0, 0.5, 1.51564),
        (0.0, 0.337, None),
        (-36.0718, 1.06, 1.48915),  # 5
        (-1.1626, 0.269, 1.85504),
        (-1.4134, 0.016, None),
        (4.6694, 0.955, 1.48915),
        (-1.3002, 0.2, 2.01169),
        (-2.0147, 0.16, None),  # 10
        (0.0, d11, None),
        (-164.6544, 0.16, 1.6052),
        (1.2497, 0.648, 1.59667),
        (4.3451, d14, None),
        (6.7639, 0.2, 1.56606),  # 15
        (3.8773, d16, None),
        (6.5091, 0.852, 1.49846),
        (-5.4683, 0.04, None),
        (2.9449, 1.34, 1.48915),
        (-4.5431, 0.11, None),  # 20
        (-3.8082, 0.327, 1.93429),
        (9.8379, 0.425, None),
        (0.0, 0.311, 1.52498),
        (0.0, 0.147, None),
        (0.0, 1.0, 1.51825),  # 25
        (0.0, 0.0, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
