"""Projection lens, eight elements, two groups. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-10.17326, 1.74e-05, -1.02e-07, 6.22e-10, -2.15e-12),
    4: (-19.16988, 1.81e-06, 3.9e-08, 3.7e-11, -6.46e-13),
    14: (-91.33926, -0.000121802, 1.14e-06, -1.34e-08, 5.7e-11),
    15: (0.3093345, 8.74e-06, -4.76e-09, 3.04e-10, -3.85e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (56.37951, 1.5, 1.5163),  # 1
    (19.45174, 2.784273, None),
    (67.52031, 4.063589, 1.6073),
    (-35.39937, 1.838138, None),
    (-115.634, 1.5, 1.5225),  # 5
    (12.79318, 4.061006, None),
    (-33.31014, 3.632139, 1.6204),
    (-22.97251, 5.274921, None),
    (47.65653, 3.315928, 1.589),
    (-19.51972, 0.15, None),  # 10
    (0.0, 8.758488, None),
    (-24.89886, 1.5, 1.8467),
    (30.70857, 3.418172, None),
    (-50.35514, 7.1, 1.5247),
    (-15.63497, 1.041066, None),  # 15
    (84.05907, 7.926621, 1.6968),
    (-28.60263, 2.135659, None),
    (0.0, 22.0, 1.6477),
    (0.0, 2.0, None),
    (0.0, 0.7, 1.5184),  # 20
    (0.0, 1.0, None),
    (0.0, 0.7, 1.523),
    (0.0, 8.0, None),  # 23
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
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
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
out["f1"] = focal_length(build(ROWS[0:8], first=1))
out["f2"] = focal_length(build(ROWS[8:17], first=9))
print(json.dumps(out))
