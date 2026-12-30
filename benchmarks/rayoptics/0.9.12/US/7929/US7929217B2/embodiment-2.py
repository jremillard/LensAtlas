"""Projection lens, five elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.326906, 4.13e-06, -2.9e-06, 3.64e-08, -1.01e-09, 2.36e-12),
    2: (-0.60578, -0.0004, -6.28e-06, 1.15e-07, -1.16e-09, -1.75e-11),
    3: (-0.17578, -0.0004, -5.47e-06, 1.77e-07, -8.86e-11, 5.08e-10),
    4: (1.239063, 0.000177, -4.3e-05, 3.77e-06, 9.94e-07, -8.04e-08),
    9: (-0.25807, -0.00015, 8.3e-07, -9.99e-09, 2.16e-11, 2e-13),
    10: (-0.91936, 0.000237, -1.23e-06, 8.54e-09, -6.88e-11, 3.63e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.21465, 0.8, 1.531),  # 1
    (6.656578, 2.896506, None),
    (5.142262, 4.176975, 1.585),
    (6.78623, 1.288012, None),
    (0.0, 1.998246, None),  # 5
    (-4.48536, 1.523313, 1.805),
    (17.12449, 3.274008, 1.804),
    (-7.61581, 0.2, None),
    (11.11574, 5.478731, 1.531),
    (-9.80452, 2.0, None),  # 10
    (0.0, 9.0, 1.569),
    (0.0, 1.5, None),
    (0.0, 0.65, 1.507),
    (0.0, 0.21, None),  # 14
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
out["image"] = focus(lens)
radius, thickness, index = ROWS[8]
out["f5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
