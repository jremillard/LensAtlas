"""Catadioptric lithography lens 1:8 NA 1.35, water immersion, 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 52
EPD = 1.0  # no value depends on it
DISTANCE = 130.20833  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-21479000.0, 3.74933e-08, 1.970547e-13, -2.130192e-19, 8.247744e-23, -8.260915e-27, 4.824234e-31, -8.680517e-36),
    19: (1.778306, -2.384853e-08, -5.523103e-13, -1.265419e-17, -8.833538e-22, 5.242704e-26, -5.020206e-30, 9.805998e-35),
    23: (-0.07011156, 3.208451e-08, 1.390429e-12, 7.954938e-17, 8.854393e-22, 7.262098e-25, -1.812557e-28, 1.120765e-32),
    27: (-0.07011156, 3.208451e-08, 1.390429e-12, 7.954938e-17, 8.854393e-22, 7.262098e-25, -1.812557e-28, 1.120765e-32),
    41: (0.4504983, -1.169682e-08, 1.259138e-13, -9.817312e-18, -2.250554e-22, 8.556556e-26, -1.082856e-29, 4.475034e-34),
    46: (-0.6849227, 4.022367e-09, 8.088426e-14, -5.19835e-19, 3.36824e-23, -1.600869e-28, 5.355569e-33, 1.335343e-38),
    50: (-0.7958376, 2.601538e-08, -1.250656e-14, -1.750622e-18, -3.218019e-22, 1.14474e-26, -1.528227e-31, 7.67295e-37),
    55: (-0.1882451, 8.953186e-09, -4.314651e-13, 6.563698e-19, 1.296406e-21, -5.35107e-26, 1.89133e-30, -2.153992e-35),
    58: (0.9996148, -1.704842e-08, -1.032246e-11, 1.856197e-15, -2.89396e-19, 3.321301e-23, -2.068161e-27, 5.463746e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-486.5653, 15.00096, 1.5609),  # 1
    (-3101.02582, 1.0, None),
    (231.06784, 31.83036, 1.5609),
    (-332567.28878, 1.0, None),
    (323.02816, 33.68869, 1.5609),  # 5
    (-1543.68665, 44.93138, None),
    (189.51087, 32.72995, 1.5609),
    (1392.22713, 1.0, None),
    (379.15724, 16.05595, 1.5609),
    (1209.58329, 118.79104, None),  # 10
    (907.52582, 15.0, 1.5609),
    (573.25035, 32.44034, None),
    (-65.26274, 54.35428, 1.5609),
    (-99.06292, 1.0, None),
    (-311.87561, 37.5572, 1.5609),  # 15
    (-135.08941, 1.00495, None),
    (542.10439, 34.59664, 1.5609),
    (-388.89034, 9.5063, None),
    (251.45912, 33.91586, 1.5609),
    (-2718.98055, 400.8964, None),  # 20
    (-169.28348, 21.21541, 1.5609),
    (-3584.89452, 29.47604, None),
    (-142.91647, 21.65833, 1.5609),
    (-550.12289, 29.06864, None),
    (-176.45169, -29.06864, "mirror"),  # 25
    (-550.12289, -21.65833, 1.5609),
    (-142.91647, -29.47604, None),
    (-3584.89452, -21.21541, 1.5609),
    (-169.28348, -288.91741, None),
    (0.0, 173.92119, "mirror"),  # 30
    (-1415.66719, 17.77721, 1.5609),
    (-434.1096, 1.06896, None),
    (-12196.01923, 27.71709, 1.5609),
    (-465.14226, 5.06132, None),
    (747.67938, 37.10629, 1.5609),  # 35
    (5377.28976, 252.60352, None),
    (0.0, -124.83676, "mirror"),
    (-192.86959, -33.38633, 1.5609),
    (-325.47941, -172.44662, None),
    (267.942, -21.92463, 1.5609),  # 40
    (-220.09999, -119.52488, None),
    (-284.81937, -21.45152, 1.5609),
    (-364.34587, -37.98167, None),
    (-320.05394, -44.49918, 1.5609),
    (-878.10201, -1.0, None),  # 45
    (-262.55054, -63.65972, 1.5609),
    (26148.4328, -62.35996, None),
    (284.13774, -22.59832, 1.5609),
    (838.8265, -1.0, None),
    (-283.84333, -45.24747, 1.5609),  # 50
    (-15023796.6998, -3.00111, None),
    (0.0, -1.0, None),
    (-276.07517, -67.68713, 1.5609),
    (-4860.73737, -1.0, None),
    (-180.69277, -61.07528, 1.5609),  # 55
    (-1039.35461, -1.0, None),
    (-92.40826, -44.33383, 1.5609),
    (-178.99277, -1.0, None),
    (-67.9329, -43.12765, 1.5018),
    (0.0, -0.46939, 1.437),  # 60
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
