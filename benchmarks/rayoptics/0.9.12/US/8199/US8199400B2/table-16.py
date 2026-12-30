"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.35, eleventh example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, 8.02e-09, 4.2e-12, -3.8e-16, 1.06e-20, 9.9e-25, -1.56e-28, 1.9e-32, -9.78e-37),
    12: (0.0, 2.78e-07, 3.61e-11, -3.72e-15, -7.33e-19, 5.93e-22, -1.48e-25, 2.05e-29, -1.01e-33),
    13: (0.0, -1.35e-07, 7.65e-12, -3.6e-15, -1.74e-18, 5.77e-22, 4.63e-26, -1.32e-29, -4.75e-35),
    19: (0.0, 3.82e-08, 4.03e-15, -2.87e-16, -4.72e-20, 4.58e-23, -1.86e-26, 3.54e-30, -2.52e-34),
    21: (-0.448249, 0.0, -6.31e-16, 3.14e-19, -2.63e-23, 1.7e-27, -6.12e-32, 1.22e-36, -1e-41),
    22: (-0.301702, 0.0, -1.93e-15, -1.03e-18, 1.15e-22, -7.31e-27, 1.26e-31, 8.96e-36, -2.9e-40),
    25: (0.0, 1.7e-07, -1.4e-11, 1.35e-15, -2.19e-19, 1.48e-23, -6.97e-28, -7.36e-32, 1.12e-35),
    27: (0.0, -1.21e-07, 1.82e-11, 6.67e-16, 8.15e-20, 3.45e-24, 3.08e-27, -5.45e-31, 1.66e-35),
    30: (0.0, 4.69e-08, 4.01e-12, -2.83e-17, -6.69e-22, 4.14e-24, -1.25e-27, 1.44e-31, -6.05e-36),
    31: (0.0, -4.37e-08, -6.8e-13, -2.42e-16, 3.15e-20, -5.56e-24, 3.74e-28, -9.55e-33, -7.2e-37),
    37: (0.0, -5.26e-08, 1.78e-13, 6.38e-17, 3.79e-21, -1.89e-25, -3.4e-31, 1.88e-35, 1.27e-39),
    40: (0.0, -3.16e-08, 1.4e-12, -1.09e-17, 6.35e-21, -5.33e-25, 2.59e-29, -6.08e-34, 8.73e-40),
    43: (0.0, 7.85e-10, 6.39e-13, -1.45e-17, 3.1e-21, 3.2e-25, -5.68e-29, 3e-33, -3.92e-38),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (203.096237, 51.348217, 1.5607857),  # 1
    (-1160.222766, 0.099783, None),
    (181.493677, 43.475858, 1.5607857),
    (-341.925526, 1.005485, None),
    (-403.858869, 11.999746, 1.5607857),  # 5
    (109.657938, 15.898981, None),
    (164.368819, 44.721199, 1.5607857),
    (77645.0807, 1.0, None),
    (95.919438, 11.999975, 1.5607857),
    (80.656102, 5.826329, None),  # 10
    (79.189771, 47.039779, 1.5607857),
    (-561.553393, 0.099927, None),
    (139.074465, 29.669365, 1.5607857),
    (-351.160951, 9.311808, None),
    (-473.600856, 10.0, 1.5607857),  # 15
    (620.385225, 33.601754, None),
    (-52.784435, 14.999981, 1.5607857),
    (-74.212989, 1.001764, None),
    (-209.153453, 84.778236, 1.5607857),
    (-130.926715, 255.559533, None),  # 20
    (-187.311637, -215.559533, "mirror"),
    (158.774035, 264.523552, "mirror"),
    (534.325629, 42.990891, 1.5607857),
    (-461.508523, 1.0, None),
    (-5934.605843, 12.000066, 1.5607857),  # 25
    (119.705874, 28.744512, None),
    (1519.32587, 12.058263, 1.5607857),
    (141.843628, 31.894192, None),
    (-915.926476, 20.162536, 1.5607857),
    (-205.883678, 1.152206, None),  # 30
    (10322.23403, 66.866508, 1.5607857),
    (-181.874156, 1.0, None),
    (-421.7412, 53.839358, 1.5607857),
    (-248.466964, 0.999941, None),
    (-1926.967116, 32.001083, 1.5607857),  # 35
    (-368.835919, 1.852034, None),
    (354.164031, 52.480694, 1.5607857),
    (-368.63102, 1.0, None),
    (-828.73625, 11.784388, 1.5607857),
    (-810.714199, 2.572951, None),  # 40
    (0.0, -1.572951, None),
    (154.167114, 46.690534, 1.5607857),
    (9845.921815, 1.0, None),
    (90.785618, 33.664668, 1.5607857),
    (224.183877, 1.0, None),  # 45
    (52.291327, 34.416469, 1.5607857),
    (0.0, 3.0, 1.43667693),  # 47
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
