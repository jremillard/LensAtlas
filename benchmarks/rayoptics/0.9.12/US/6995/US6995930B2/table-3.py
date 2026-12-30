"""Lithography lens with a concave mirror, 193 nm, NA 1.1, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 37.996305  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -1.17e-08, -5.58e-14, -6.44e-18, -4.47e-23, -7.31e-27, 3.72e-32),
    8: (0.0, 7.1e-10, 1.16e-14, 8.33e-19, -4.54e-23, 1.09e-27, -1.31e-33),
    11: (0.0, 4.43e-09, -4.74e-14, 1.4e-18, -5.27e-24, -6.31e-28, 2.42e-32),
    13: (0.0, -7.25e-09, 2.48e-14, 1.28e-20, -1.12e-22, 8.33e-27, -1.64e-31),
    20: (0.0, -7.25e-09, 2.48e-14, 1.28e-20, -1.12e-22, 8.33e-27, -1.64e-31),
    22: (0.0, 4.43e-09, -4.74e-14, 1.4e-18, -5.27e-24, -6.31e-28, 2.42e-32),
    25: (0.0, 7.1e-10, 1.16e-14, 8.33e-19, -4.54e-23, 1.09e-27, -1.31e-33),
    29: (0.0, -2.55e-10, 6.17e-14, 6.21e-20, -2.57e-23, 4.83e-28, 1.36e-33),
    31: (0.0, -9.67e-09, 7.64e-13, -1.96e-17, 7.03e-22, -1.82e-26, -1.31e-31),
    33: (0.0, 3.12e-08, -1.51e-12, 2.25e-17, 8.5e-23, -1.19e-26, 6.28e-31),
    35: (0.0, -9.65e-09, 6.13e-13, -8.81e-18, -3.92e-23, 5.57e-27, -8.11e-32),
    40: (0.0, 7.8e-09, -1.23e-13, 3.25e-19, 6.27e-25, 3.07e-27, -5.63e-32),
    43: (0.0, -3.26e-08, 5.62e-13, -4.68e-17, 1.11e-20, -6.32e-25, 8.86e-30),
    45: (0.0, -8.42e-08, -1.69e-11, 1.72e-16, -5.74e-19, 7.64e-23, -1.33e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 10.0, 1.56097018),
    (0.0, 0.5, None),
    (3088.17282, 10.0, 1.56097018),
    (0.0, 60.0, None),  # 5
    (0.0, 0.0, None),
    (0.0, 134.465366, None),
    (302.601867, 34.401664, 1.56097018),
    (705.234819, 68.979243, None),
    (251.382127, 33.175965, 1.56097018),  # 10
    (426.058169, 289.332591, None),
    (-260.112697, 20.0, 1.56097018),
    (-572.625245, 42.216988, None),
    (-171.019518, 20.0, 1.56097018),
    (-855.924382, 37.063295, None),  # 15
    (0.0, 0.0, None),
    (-264.447259, -37.063295, "mirror"),
    (-855.924382, -20.0, 1.56097018),
    (-171.019518, -42.216988, None),
    (-572.625245, -20.0, 1.56097018),  # 20
    (-260.112697, -289.332591, None),
    (426.058169, -33.175965, 1.56097018),
    (251.382127, -68.979243, None),
    (705.234819, -34.401664, 1.56097018),
    (302.601867, -148.236577, None),  # 25
    (0.0, -76.228794, None),
    (0.0, 0.0, None),
    (0.0, -201.841415, None),
    (-1761.166817, -50.475596, 1.56097018),
    (358.244969, -284.608494, None),  # 30
    (-303.934833, -35.0, 1.56097018),
    (-509.53353, -7.170752, None),
    (-370.904878, -20.000366, 1.56097018),
    (-211.313761, -62.331548, None),
    (-290.910582, -56.153178, 1.56097018),  # 35
    (1106.757797, -68.197851, None),
    (178.11746, -59.999881, 1.56097018),
    (214.351289, 12.84922, None),
    (0.0, -24.486144, None),
    (-277.046273, -63.368104, 1.56097018),  # 40
    (757.891281, -0.999992, None),
    (-127.447162, -72.144248, 1.56097018),
    (-316.261462, -0.099994, None),
    (-137.334842, -47.277234, 1.56097018),
    (-210.414165, -0.999989, None),  # 45
    (-110.455126, -44.071322, 1.56097018),  # 46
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
