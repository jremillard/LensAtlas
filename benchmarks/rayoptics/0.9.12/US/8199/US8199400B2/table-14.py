"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.3, ninth example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, 3.78e-08, 2.66e-12, -1.97e-16, 2.37e-20, -2.23e-24, 1.48e-28, -9.02e-34, -2.19e-37),
    12: (0.0, 3.57e-07, 1.96e-11, 6.31e-15, -9.55e-19, -2.55e-22, -8.65e-26, 2.04e-29, -1.29e-32),
    13: (0.0, -5.44e-08, -2.4e-11, 8.87e-15, -7.06e-18, 1.67e-21, -2.22e-25, -1.24e-28, 8.07e-33),
    19: (0.0, 3.83e-08, 2.56e-13, -2.12e-16, 5.73e-21, -1e-24, 2.39e-28, 1.26e-32, -1.88e-36),
    21: (-0.447479, 0.0, -5.59e-16, 3.43e-19, -3.56e-23, 2.72e-27, -1.16e-31, 2.72e-36, -2.6e-41),
    22: (-0.269196, 0.0, -2.35e-15, 4.59e-21, -1.95e-23, 2.32e-27, -1.42e-31, 4.52e-36, -5.19e-41),
    24: (0.0, -1.9e-07, -9.95e-12, -5.46e-16, 1.36e-20, 1.11e-23, -1.76e-27, 1.2e-30, -6.74e-35),
    25: (0.0, -1.07e-07, 1.9e-12, -1.31e-16, -8.66e-20, 6.8e-23, -1.45e-26, 3.34e-30, -2.43e-34),
    28: (0.0, 7.94e-08, 3.38e-12, 5.77e-17, -3.25e-20, -2.17e-25, 4.68e-30, 4.57e-32, 1.76e-36),
    29: (0.0, -4.11e-08, -9.39e-13, -3.94e-17, 7.4e-21, -7.5e-24, 1.58e-27, -1.55e-31, 6.35e-36),
    35: (0.0, -5.52e-08, 2.65e-13, 8.42e-17, 3.45e-21, -2.31e-25, 2.28e-31, 2.16e-35, 2.04e-39),
    38: (0.0, -1.11e-08, 8.65e-13, 3.74e-17, 3.35e-21, -4.18e-25, 2.67e-29, -8.47e-34, 5.77e-39),
    41: (0.0, -2.87e-08, 2.22e-12, -1.63e-16, 2.19e-20, -1.18e-24, -2.24e-29, 5.71e-33, -1.82e-37),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (264.155216, 53.039363, 1.5607857),  # 1
    (-708.29109, 15.80469, None),
    (198.655375, 49.267177, 1.5607857),
    (-296.847851, 1.032629, None),
    (188395.3333, 12.000019, 1.5607857),  # 5
    (102.545536, 14.972935, None),
    (142.785896, 38.44762, 1.5607857),
    (7336.068136, 1.0, None),
    (106.928203, 12.000081, 1.5607857),
    (85.093164, 1.641753, None),  # 10
    (76.898689, 64.469228, 1.5607857),
    (-453690.3967, 0.494708, None),
    (151.681366, 18.484685, 1.5607857),
    (-363.490767, 1.138548, None),
    (-423.037048, 10.0, 1.5607857),  # 15
    (513.67606, 37.991004, None),
    (-54.826872, 16.135714, 1.5607857),
    (-76.475326, 2.91112, None),
    (-235.467293, 87.250476, 1.5607857),
    (-123.833603, 270.153968, None),  # 20
    (-189.904942, -230.153968, "mirror"),
    (175.052549, 279.034717, "mirror"),
    (584.131276, 18.62041, 1.5607857),
    (111.389792, 27.300612, None),
    (-1516.326452, 12.000002, 1.5607857),  # 25
    (147.378607, 31.451574, None),
    (-362.020208, 12.0, 1.5607857),
    (-208.499815, 1.640751, None),
    (2551.550571, 58.800655, 1.5607857),
    (-162.566587, 1.0, None),  # 30
    (-596.110808, 30.823878, 1.5607857),
    (-242.915533, 1.000004, None),
    (-1403.743088, 66.546477, 1.5607857),
    (-315.509469, 1.000866, None),
    (408.007384, 50.326509, 1.5607857),  # 35
    (-350.602433, 1.0, None),
    (-1141.174919, 18.698745, 1.5607857),
    (-446.728577, -3.536343, None),
    (0.0, 4.536343, None),
    (159.383791, 42.840202, 1.5607857),  # 40
    (3177.374501, 1.0, None),
    (78.804469, 35.408881, 1.5607857),
    (170.008236, 1.0, None),
    (55.898462, 33.213214, 1.5607857),
    (0.0, 3.0, 1.43667693),  # 45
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
