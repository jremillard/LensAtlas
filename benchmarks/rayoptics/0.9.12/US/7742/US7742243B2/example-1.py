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
    3: (-10.97392, 1.82963e-05, -9.26848e-08, 5.59189e-10, -1.98742e-12),
    4: (-22.43766, 3.49e-06, 2.72e-08, 7.02e-11, -7.8e-13),
    14: (-79.16789, -0.000108162, 9e-07, -9.89e-09, 3.47e-11),
    15: (0.4065924, 1.07e-05, 8.96e-09, 2.79e-10, -2.67e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (56.088, 1.5, 1.589),  # 1
    (23.041, 2.111, None),
    (66.179, 4.045, 1.6073),
    (-39.229, 2.771, None),
    (-79.672, 1.5, 1.571),  # 5
    (13.178, 3.771, None),
    (-35.77, 3.156, 1.744),
    (-24.669, 5.28, None),
    (43.254, 3.481, 1.589),
    (-19.618, 0.15, None),  # 10
    (0.0, 9.834, None),
    (-25.202, 1.5, 1.8467),
    (32.223, 3.46, None),
    (-49.8, 7.1, 1.5247),
    (-16.129, 0.246, None),  # 15
    (72.513, 7.946, 1.6968),
    (-29.765, 2.15, None),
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
