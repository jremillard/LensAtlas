"""Zoom lens, 6 elements, 10 to 25 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d5, d12
    1: (1.7, 22.507, 7.128911),
    2: (23.81, 0.4, 7.120057),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.0017215, -1.606e-05, 3.8639e-07),
}  # fmt: skip


def rows(d3, d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (30.2711, 1.4, 1.80518),  # 1
        (19.4182, 4.6, 1.60311),
        (381.9549, d3, None),
        (-66.6923, 1.4, 1.6516),
        (19.8213, d5, None),  # 5
        (5.9984, 2.9, 1.7725),
        (25.3722, 1.0, None),
        (0.0, 1.9702, None),
        (-10.7502, 1.0, 1.80518),
        (7.1338, 0.3131, None),  # 10
        (8.0711, 1.8, 1.7725),
        (-11.7568, d12, None),  # 12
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
print(json.dumps(out))
