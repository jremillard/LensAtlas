"""Microscope objective with mirrors for large samples, 6x, NA 0.7, field 28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 6.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.93e-09, 3.1e-13, -5.79e-18, 1.82e-21, -8.43e-26, -3.48e-29, 3e-33),
    3: (0.0, 5.86e-08, 4.82e-12, 6.9e-16, -1.11e-19, 2.52e-23, -2.18e-27, 1.21e-31),
    6: (-0.0545, 1.46e-08, 6.21e-13, 5.96e-17, -8.74e-21, 1.34e-24, -8.48e-29, 2.92e-33),
    9: (0.0, 5.86e-08, 4.82e-12, 6.9e-16, -1.11e-19, 2.52e-23, -2.18e-27, 1.21e-31),
    11: (0.0, -1.93e-09, 3.1e-13, -5.79e-18, 1.82e-21, -8.43e-26, -3.48e-29, 3e-33),
    13: (0.0, 5.86e-08, 4.82e-12, 6.9e-16, -1.11e-19, 2.52e-23, -2.18e-27, 1.21e-31),
    16: (-0.0545, 1.46e-08, 6.21e-13, 5.96e-17, -8.74e-21, 1.34e-24, -8.48e-29, 2.92e-33),
    19: (0.0, 2.47e-06, -8.65e-10, 8.3e-13, -8.02e-16, 3.3e-19, 0.0, 0.0),
    24: (0.0, 1.96e-06, 1.79e-10, 7.72e-14, -4.13e-17, 2.58e-20, 0.0, 0.0),
    25: (0.0, -1.68e-06, 2.39e-10, -2.18e-13, 6e-17, -1.67e-20, 0.0, 0.0),
    32: (0.0, 1.48e-07, 3.92e-11, 7.68e-15, -3.88e-19, 5.62e-23, 0.0, 0.0),
    35: (0.0, 3.1e-07, 1.04e-10, 2.08e-14, -4.65e-18, 1.54e-21, 0.0, 0.0),
    42: (0.0, -2.4e-08, -3.46e-13, 1.26e-16, -6.8e-21, 1.03e-25, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (461.73, 10.0, 1.6031),  # 1
    (1120.55, 79.64, None),
    (-106.2, 9.0, 1.6541),
    (-197.77, 2.0, None),
    (-185.42, 9.67, 1.8042),  # 5
    (-152.17, -9.67, "mirror"),
    (-185.42, -2.0, None),
    (-197.77, -9.0, 1.6541),
    (-106.2, -79.64, None),
    (1120.55, -10.0, 1.6031),  # 10
    (461.73, 10.0, "mirror"),
    (1120.55, 79.64, None),
    (-106.2, 9.0, 1.6541),
    (-197.77, 2.0, None),
    (-185.42, 9.67, 1.8042),  # 15
    (-152.17, 20.3, None),
    (64.13, 4.25, 1.804),
    (189.21, 5.05, None),
    (-83.43, 7.0, 1.706),
    (89.39, 8.41, 1.7264),  # 20
    (-287.04, 1.0, None),
    (80.68, 1.36, None),
    (102.32, 5.62, 1.804),
    (4255.7, 7.13, None),
    (54.32, 18.2, 1.804),  # 25
    (-169.08, 38.03, None),
    (0.0, 0.0, None),
    (112.01, 28.58, 1.6393),
    (-47.4, 6.0, 1.8052),
    (468.82, 12.65, None),  # 30
    (299.8, 30.0, 1.8046),
    (-76.74, 0.5, None),
    (173.71, 15.0, 1.8043),
    (-786.95, 24.66, None),
    (-62.97, 4.0, 1.7339),  # 35
    (206.43, 35.4, None),
    (-50.06, 28.18, 1.804),
    (-75.07, 3.0, None),
    (-327.29, 23.25, 1.8048),
    (-134.69, 6.36, None),  # 40
    (322.77, 18.82, 1.8052),
    (19763.06, 30.94, None),  # 42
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["fG1"] = focal_length(build(ROWS[0:16], first=1))
out["fL1"] = focal_length(build(ROWS[2:4], first=3))
out["m"] = None  # this program cannot calculate it
print(json.dumps(out))
