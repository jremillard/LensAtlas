"""Magnifying endoscope objective, 11 elements, up to 2.9 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.067  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d17
    1: (24.0, 2.04, 0.1, 2.88),
    2: (0.97, 3.01, 0.97, 1.04),
    3: (0.02, 0.08, 4.61, 0.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 0.0013312, 0.00230926, -0.00121392, 0.000268075),
}  # fmt: skip


def rows(d8, d14, d17):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.26, 1.88814),  # 1
        (1.0783, 0.84, None),
        (0.0, 0.4, 1.51564),
        (0.0, 0.3, None),
        (-12.9582, 0.378, 1.59143),  # 5
        (-3.339, 0.244, None),
        (-2.4574, 0.752, 1.59911),
        (-1.8586, d8, None),
        (2.7326, 0.16, 1.88815),
        (1.4033, 0.04, None),  # 10
        (1.3935, 0.628, 1.48915),
        (-1.1556, 0.172, 2.01169),
        (-1.595, 0.072, None),
        (0.0, d14, None),
        (-17.0817, 0.2, 1.48915),  # 15
        (1.2784, 0.372, 1.69417),
        (1.7155, d17, None),
        (6.0465, 0.625, 1.49846),
        (-6.142, 0.014, None),
        (4.3161, 0.858, 1.49846),  # 20
        (-5.0355, 0.04, None),
        (12.2602, 0.3, 1.93429),
        (4.4444, 1.932, None),
        (0.0, 0.6, 1.52498),
        (0.0, 0.18, None),  # 25
        (0.0, 1.0, 1.51825),
        (0.0, 0.0, None),  # 27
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
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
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
