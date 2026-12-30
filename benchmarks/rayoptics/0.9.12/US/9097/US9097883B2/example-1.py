"""Microscope objective with mirrors for large samples, 6x, NA 0.7, field 28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it
DISTANCE = 6.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -9.89e-09, 1.27e-13, -7.8e-17, 1.31e-20, -2.12e-24, 1.95e-28, -6.99e-33),
    3: (0.0, 1.13e-07, 3.42e-12, 3.37e-16, -1.64e-20, 7.19e-25, 7.88e-29, -1.02e-32),
    6: (0.36, 3.06e-08, 1.1e-12, 6.41e-17, 9.78e-22, 1.14e-25, 2.56e-30, 1.33e-34),
    9: (0.0, 1.13e-07, 3.42e-12, 3.37e-16, -1.64e-20, 7.19e-25, 7.88e-29, -1.02e-32),
    11: (0.0, -9.89e-09, 1.27e-13, -7.8e-17, 1.31e-20, -2.12e-24, 1.95e-28, -6.99e-33),
    13: (0.0, 1.13e-07, 3.42e-12, 3.37e-16, -1.64e-20, 7.19e-25, 7.88e-29, -1.02e-32),
    16: (0.36, 3.06e-08, 1.1e-12, 6.41e-17, 9.78e-22, 1.14e-25, 2.56e-30, 1.33e-34),
    17: (0.0, -1.49e-06, -2.02e-10, 1.78e-14, 7.69e-16, -2.65e-18, 2.14e-21, 0.0),
    19: (0.0, 3.95e-06, -5.28e-09, 7.87e-12, -8.77e-15, 4.76e-18, -5.26e-29, 0.0),
    22: (0.0, -2.82e-06, 1.03e-09, -1.09e-12, 9.08e-16, -4.88e-19, 1.31e-22, -1e-26),
    29: (0.0, 3.58e-07, 6.24e-11, -8.56e-14, 8.23e-17, -5.35e-20, 1.98e-23, -3.14e-27),
    31: (0.0, 2.85e-07, 4.41e-12, 1.17e-14, -2.14e-18, 6.95e-22, -1.12e-25, 1.47e-29),
    34: (0.0, -7.58e-10, -1.02e-10, 3.93e-14, -1.53e-17, 4.61e-21, -8.62e-25, 7.52e-29),
    39: (0.0, 1.17e-09, -1.75e-11, 1.56e-15, 1.53e-19, -1.02e-22, 1.38e-26, -6.87e-31),
    43: (0.0, -5.72e-08, 7.68e-12, 7.2e-16, -4.54e-19, 7.46e-23, -5.58e-27, 1.61e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (337.13, 13.7, 1.8052),  # 1
    (374.52, 65.18, None),
    (-120.72, 9.2, 1.5237),
    (-213.77, 8.82, None),
    (-174.37, 9.49, 1.5889),  # 5
    (-152.43, -9.49, "mirror"),
    (-174.37, -8.82, None),
    (-213.77, -9.2, 1.5237),
    (-120.72, -65.18, None),
    (374.52, -13.7, 1.8052),  # 10
    (337.13, 13.7, "mirror"),
    (374.52, 65.18, None),
    (-120.72, 9.2, 1.5237),
    (-213.77, 8.82, None),
    (-174.37, 9.49, 1.5889),  # 15
    (-152.43, 3.0, None),
    (983.84, 3.61, 1.804),
    (-206.61, 9.98, None),
    (-87.23, 8.91, 1.7395),
    (136.9, 12.01, 1.804),  # 20
    (-70.3, 0.5, None),
    (60.02, 21.77, 1.804),
    (-103.47, 3.64, 1.7346),
    (106.25, 13.87, 1.804),
    (-115.15, 35.52, None),  # 25
    (0.0, 0.0, None),
    (175.99, 16.45, 1.8041),
    (-88.7, 4.48, 1.7208),
    (-423.28, 34.79, None),
    (-291.12, 20.41, 1.8044),  # 30
    (-74.03, 0.5, None),
    (127.61, 20.29, 1.804),
    (-373.57, 5.61, None),
    (-351.62, 6.26, 1.7799),
    (86.74, 68.63, None),  # 35
    (-88.66, 6.6, 1.5934),
    (-554.01, 20.77, None),
    (-103.78, 7.72, 1.6578),
    (-170.99, 4.05, None),
    (-181.71, 23.65, 1.804),  # 40
    (-103.36, 0.5, None),
    (1023.54, 24.07, 1.804),
    (-289.07, 10.0, None),  # 43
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
