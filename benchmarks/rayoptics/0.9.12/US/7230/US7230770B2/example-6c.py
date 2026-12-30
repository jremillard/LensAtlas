"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it
DISTANCE = 599.257  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 8.418811e-07, 8.18624e-10, 1.108474e-12, -1.824174e-16, -3.571742e-19, 2.720491e-22),
    2: (-1.0, 3.549935e-06, 8.449522e-10, -3.380142e-12, 1.522337e-15, 1.661974e-16, -2.390803e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (68.0217, 6.0, 1.491738),  # 1
    (19.1531, 23.16647, None),
    (-198.7631, 2.5, 1.617998),
    (18.2449, 30.50182, None),
    (0.0, 25.0, None),  # 5
    (34.4684, 3.0, 1.805181),
    (113.4169, 1.0, None),
    (0.0, 6.20683, None),
    (0.0, 10.79594, None),
    (0.0, 4.2, None),  # 10
    (74.9189, 5.5, 1.496998),
    (-15.9984, 1.2, 1.834803),
    (59.1066, 0.7, None),
    (30.6063, 6.6, 1.56384),
    (-30.6063, 0.2, None),  # 15
    (318.8753, 1.2, 1.803996),
    (16.4514, 8.4, 1.496998),
    (-54.864, 0.2, None),
    (24.0116, 6.0, 1.496998),
    (-110.2028, 6.0, None),  # 20
    (0.0, 23.0, 1.5168),
    (0.0, 5.5, None),
    (0.0, 3.0, 1.5094),
    (0.0, 0.47998, None),  # 24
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
