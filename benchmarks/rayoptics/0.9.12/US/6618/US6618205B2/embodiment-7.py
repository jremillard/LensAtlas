"""Endoscope objective with two focal lengths for a close look, 1.33 to 1.92 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.067  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d11
    1: (10.0, 1.98, 1.24, 0.05),
    2: (2.5, 1.23, 3.31, 0.05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 0.083199, -0.099859, 0.08632),
}  # fmt: skip


def rows(d2, d8, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (1.245, d2, None),
        (0.0, 0.06, None),
        (6.264, 0.8, 1.83481),
        (-2.184, 1.16, None),  # 5
        (22.12, 0.3, 1.84666),
        (1.402, 1.34, 1.58913),
        (-2.249, d8, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.3, 1.53113),  # 10
        (0.0, d11, None),  # 11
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
print(json.dumps(out))
