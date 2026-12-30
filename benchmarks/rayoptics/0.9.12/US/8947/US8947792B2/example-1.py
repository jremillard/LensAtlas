"""Compact projection lens, 7.2 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.36  # no value depends on it
DISTANCE = 650.0  # of the object

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.0, -2.0522e-05, 0.0, -0.0021713, 0.0010645, 0.00012716, -0.0002024, 2.7888e-05, 0.0, 0.0),
    2: (0.0, -0.0050189, 0.0, 0.0023076, -0.0019805, -0.00010892, 0.00045598, -0.00010471, 0.0, 0.0),
    8: (0.0, -0.00055378, 0.00013756, -7.2296e-05, 1.0758e-05, 1.1263e-06, -3.4737e-07, -4.5875e-08, 1.2692e-08, -4.1538e-10),
    9: (0.0, 0.00067181, -1.2216e-05, -8.6767e-06, -4.0784e-06, 7.7699e-07, 1.5478e-07, -2.5932e-08, -9.1712e-09, 1.5781e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.62, 1.97, 1.6336),  # 1
    (-10.72, 1.32, None),
    (0.0, 0.8, None),
    (-2.5, 0.6, 1.8467),
    (0.0, 0.1, None),  # 5
    (-32.99, 3.72, 1.7292),
    (-4.43, 0.1, None),
    (7.18, 4.12, 1.5101),
    (-13.44, 2.37, None),
    (0.0, 6.1, 1.6385),  # 10
    (0.0, 0.4, 1.4875),
    (0.0, 0.0, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
