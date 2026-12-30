"""Catadioptric lithography lens 1:4 NA 1.3, water immersion, 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 54
EPD = 1.0  # no value depends on it
DISTANCE = 45.17502  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-0.8457059, 3.730962e-08, 6.94104e-13, 4.119594e-18, 3.880816e-22, -1.180363e-25, 8.990058e-30, -2.630036e-34),
    19: (0.8631092, -1.076495e-08, -1.450559e-13, -2.255607e-18, -2.209803e-23, -2.067162e-27, 5.778163e-32, -1.858768e-36),
    23: (-0.2099377, 1.960978e-08, 1.240831e-12, 5.572912e-17, 1.981631e-21, 7.947697e-26, 2.209766e-30, 7.635654e-35),
    27: (-0.2099377, 1.960978e-08, 1.240831e-12, 5.572912e-17, 1.981631e-21, 7.947697e-26, 2.209766e-30, 7.635654e-35),
    43: (19.33946, -1.18625e-08, -2.597548e-13, -1.393731e-17, -8.816454e-23, -6.459428e-26, 3.206873e-30, -2.320899e-34),
    48: (-0.7834348, 5.135736e-09, 1.305507e-13, -9.684862e-19, 7.766507e-23, -1.209707e-27, 2.935626e-32, -1.92535e-37),
    52: (-0.06051382, 2.15503e-08, -7.945184e-14, 2.282806e-18, -2.592429e-22, 7.085388e-27, -8.300162e-32, 3.730985e-37),
    57: (-0.2118548, 9.876014e-09, 2.499851e-15, -7.65128e-18, 3.142967e-22, 3.052543e-26, -1.178103e-30, 1.295929e-35),
    60: (0.9389581, -3.706946e-08, -5.025562e-12, 6.705793e-16, -8.669953e-20, 1.437866e-23, -1.256408e-27, 5.393982e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-163.55145, 40.20723, 1.5609),  # 1
    (-359.84795, 1.0, None),
    (626.20592, 22.39508, 1.5609),
    (-405.0, 1.0, None),
    (399.06366, 28.8588, 1.5018),  # 5
    (-653.82642, 1.0, None),
    (241.35887, 37.1157, 1.5609),
    (-951.60096, 42.4289, None),
    (120.13808, 50.0, 1.5609),
    (949.99519, 21.58565, None),  # 10
    (-720.92407, 50.0, 1.5609),
    (1601.86158, 69.82644, None),
    (-81.61049, 50.0, 1.5609),
    (-105.0, 80.96225, None),
    (-333.25886, 50.0, 1.5609),  # 15
    (-198.02368, 1.0, None),
    (-3973.53837, 44.82861, 1.5018),
    (-304.90999, 1.0, None),
    (275.32316, 50.87725, 1.5018),
    (-1869.89917, 526.38065, None),  # 20
    (-216.40277, 16.3445, 1.5609),
    (647.47738, 45.17972, None),
    (-144.10382, 17.977, 1.5609),
    (-464.80018, 39.11417, None),
    (-196.61753, -39.11417, "mirror"),  # 25
    (-464.80018, -17.977, 1.5609),
    (-144.10382, -45.17972, None),
    (647.47738, -16.3445, 1.5609),
    (-216.40277, -445.88654, None),
    (0.0, 229.9065, "mirror"),  # 30
    (-1262.48951, 22.8387, 1.5609),
    (-540.95423, 1.0, None),
    (5306.05887, 25.93914, 1.5609),
    (-966.16176, 1.0, None),
    (785.96285, 31.80902, 1.5609),  # 35
    (-3720.18615, 386.30091, None),
    (0.0, -163.96908, "mirror"),
    (-211.23856, -43.25638, 1.5609),
    (-434.04046, -113.09484, None),
    (-6008.82934, -18.0, 1.5609),  # 40
    (-155.41531, -74.07301, None),
    (645.49454, -18.0, 1.5609),
    (-734.5203, -55.67757, None),
    (-290.87337, -15.37576, 1.5609),
    (-337.78602, -30.06546, None),  # 45
    (-346.14457, -44.99901, 1.5609),
    (-2057.5028, -1.0, None),
    (-301.88346, -65.97155, 1.5609),
    (940.17883, -40.10072, None),
    (305.94369, -23.78347, 1.5609),  # 50
    (3176.73354, -1.0, None),
    (-367.85832, -50.82828, 1.5609),
    (1232.69785, -1.0, None),
    (0.0, -1.0081, None),
    (-376.13288, -64.87849, 1.5609),  # 55
    (1468.96802, -1.0, None),
    (-199.03661, -65.00145, 1.5609),
    (12769.9373, -1.0, None),
    (-91.80284, -45.69624, 1.5609),
    (-180.85062, -1.0, None),  # 60
    (-88.05912, -48.98059, 1.5018),
    (0.0, -0.48376, 1.437),  # 62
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
