"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it
DISTANCE = 599.369  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.19827e-06, 7.655854e-11, 6.670201e-13, -4.98929e-17, -1.950617e-19, 1.269622e-22),
    2: (-1.0, 6.217412e-06, 2.129863e-09, 2.974131e-12, -2.250075e-14, 1.068665e-16, -1.19199e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (65.3853, 6.5, 1.491738),  # 1
    (19.0716, 23.26755, None),
    (-630.95, 2.5, 1.617998),
    (20.07, 37.72846, None),
    (0.0, 25.0, None),  # 5
    (58.17, 3.0, 1.805181),
    (-714.8, 11.35599, None),
    (0.0, 16.40409, None),
    (93.7, 4.0, 1.496998),
    (-19.1, 1.0, 1.834803),  # 10
    (54.76, 1.0, None),
    (34.59, 5.2, 1.48749),
    (-34.59, 0.5, None),
    (69.5, 1.2, 1.799512),
    (19.588, 7.2, 1.498),  # 15
    (-67.682, 0.2, None),
    (32.0, 6.22, 1.48749),
    (-64.8138, 6.0, None),
    (0.0, 23.0, 1.5168),
    (0.0, 5.5, None),  # 20
    (0.0, 3.0, 1.5094),
    (0.0, 0.48107, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
