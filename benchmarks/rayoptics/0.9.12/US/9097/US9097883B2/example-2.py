"""Microscope objective with mirrors for large samples, 6x, NA 0.7, field 28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 6.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -6.82e-09, -9.57e-14, -1.01e-17, 1.31e-22, -1.53e-25, 2.39e-29, -1.04e-33),
    3: (0.0, 7.48e-08, 4.86e-12, 1.54e-16, 1.79e-21, 1.27e-24, -9.92e-29, 3.62e-33),
    6: (0.354, 2.22e-08, 8.79e-13, 2.9e-17, 9.81e-22, 7.86e-26, -1.81e-30, 1.52e-34),
    9: (0.0, 7.48e-08, 4.86e-12, 1.54e-16, 1.79e-21, 1.27e-24, -9.92e-29, 3.62e-33),
    11: (0.0, -6.82e-09, -9.57e-14, -1.01e-17, 1.31e-22, -1.53e-25, 2.39e-29, -1.04e-33),
    13: (0.0, 7.48e-08, 4.86e-12, 1.54e-16, 1.79e-21, 1.27e-24, -9.92e-29, 3.62e-33),
    16: (0.354, 2.22e-08, 8.79e-13, 2.9e-17, 9.81e-22, 7.86e-26, -1.81e-30, 1.52e-34),
    17: (0.0, -3.6e-06, -9.38e-10, 1.4e-12, -1.57e-15, 1.96e-18, -2.7e-33, -1.75e-24),
    19: (0.0, 7.53e-06, -4.06e-09, 2.99e-12, -1.77e-15, -6.32e-19, -1.68e-34, 1.73e-24),
    22: (0.0, -3.34e-06, 1.42e-09, -1.56e-12, 1.18e-15, -5.35e-19, 3.14e-23, 5.11e-26),
    28: (0.0, 1.13e-07, 2.12e-11, -1.26e-16, -4.38e-18, 6.5e-21, 1.59e-24, -2.42e-27),
    31: (0.0, 2.94e-07, 2.33e-11, 3.36e-15, 1.01e-19, 3.47e-23, -1.47e-27, 1.22e-30),
    34: (0.0, -2.57e-09, -3e-11, 1.16e-14, -3.85e-18, 1.13e-21, -2.72e-25, 3.1e-29),
    37: (0.0, -9.41e-08, 4.24e-12, 1.97e-15, -6.89e-19, 1.25e-22, -1.25e-26, 5.35e-31),
    41: (0.0, -8.24e-08, 1.57e-12, 8.65e-16, -2.47e-19, 2.63e-23, -1.45e-27, 3.39e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (390.58, 10.0, 1.8052),  # 1
    (432.37, 81.29, None),
    (-119.76, 9.0, 1.5087),
    (-241.63, 6.54, None),
    (-195.4, 9.0, 1.7726),  # 5
    (-163.28, -9.0, "mirror"),
    (-195.4, -6.54, None),
    (-241.63, -9.0, 1.5087),
    (-119.76, -81.29, None),
    (432.37, -10.0, 1.8052),  # 10
    (390.58, 10.0, "mirror"),
    (432.37, 81.29, None),
    (-119.76, 9.0, 1.5087),
    (-241.63, 6.54, None),
    (-195.4, 9.0, 1.7726),  # 15
    (-163.28, 3.0, None),
    (-586.62, 4.0, 1.804),
    (-192.54, 4.92, None),
    (-95.85, 6.07, 1.6264),
    (80.99, 12.2, 1.7053),  # 20
    (-79.05, 1.34, None),
    (77.57, 14.24, 1.804),
    (-75.54, 4.0, 1.5861),
    (308.44, 9.36, 1.804),
    (-158.65, 29.41, None),  # 25
    (260.65, 13.44, 1.7022),
    (-59.0, 4.0, 1.8052),
    (-84.22, 8.0, None),
    (0.0, 52.04, None),
    (2550.04, 22.62, 1.7977),  # 30
    (-82.71, 0.5, None),
    (154.2, 13.22, 1.8043),
    (1196.56, 20.48, None),
    (-244.57, 6.0, 1.717),
    (94.75, 59.28, None),  # 35
    (-65.02, 10.0, 1.5502),
    (699.95, 9.25, None),
    (-432.81, 35.0, 1.804),
    (-104.32, 0.5, None),
    (-22758.34, 25.3, 1.8041),  # 40
    (-287.63, 10.0, None),  # 41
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
