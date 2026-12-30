"""Small wide-angle projection lens f/2.8, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.076  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.6544, 0.11192, -0.038564, 0.0076475, 4.5286e-05, -0.00045501, 0.00011758, -1.0982e-05),
    2: (-150.6171, 0.30015, -0.21827, 0.26531, -0.16131, -0.003027, 0.049111, -0.015123),
    6: (-60.3983, 0.0044291, 0.0063563, -0.0027209, 0.0011149, -0.0017835, 0.0010267, -0.00011724),
    7: (-2.6443, -0.0044377, 0.00018424, 0.002821, -0.0012475, 0.0011221, -0.0007888, 0.00018278),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2163, 0.4717, 1.5351),  # 1
    (-3.8848, 0.5552, None),
    (0.0, 2.55, 1.5168),
    (0.0, 0.1, None),
    (0.0, 1.4357, None),  # 5
    (17.8461, 1.1684, 1.5351),
    (-2.6404, 0.0921, None),
    (8.779, 1.8211, 1.6385),
    (-5.3074, 2.9059, None),  # 9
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
