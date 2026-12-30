"""Projection objective for lithography at 193 nm, one concave mirror and two folding mirrors, NA 1.25 in water. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 52
EPD = 1.0  # no value depends on it
DISTANCE = 81.9091  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 7.81812e-08, 6.03387e-13, 3.16794e-16, -3.45599e-20, 1.67268e-24, 0.0),
    15: (0.0, -1.14607e-08, 4.60861e-13, -1.61766e-17, -5.41414e-24, 5.36076e-27, -1.16131e-31),
    20: (0.0, 1.2953e-08, 2.7932e-13, -1.95862e-17, 6.49032e-22, -1.02409e-26, -4.0645e-32),
    22: (0.0, -8.88014e-08, -3.40911e-12, -1.98985e-16, -1.45801e-20, -9.23066e-26, -1.3073e-28),
    30: (0.0, -8.88014e-08, -3.40911e-12, -1.98985e-16, -1.45801e-20, -9.23066e-26, -1.3073e-28),
    39: (0.0, -3.21829e-08, 4.08976e-13, 9.4619e-17, -1.12686e-20, 1.09349e-24, -2.30304e-29),
    41: (0.0, -1.40846e-08, 3.73235e-12, 5.7817e-17, 4.02044e-20, 1.81116e-24, -3.46502e-28),
    43: (0.0, 3.76564e-08, 2.04565e-12, 6.72661e-17, 3.35779e-21, -5.51576e-25, 2.95829e-28),
    46: (0.0, 1.54429e-08, -1.52631e-13, -1.17235e-17, -3.02626e-22, -2.0507e-28, 3.61487e-31),
    51: (0.0, -9.78469e-09, 2.15545e-14, -2.66488e-17, 1.19902e-21, -2.50321e-26, 2.10016e-31),
    58: (0.0, 2.76215e-09, -4.06793e-12, 4.51389e-16, -5.07074e-20, 1.83976e-24, -6.22513e-29),
    60: (0.0, -1.08228e-07, -9.51194e-12, 1.14605e-15, -1.274e-19, 1.59438e-23, -5.73173e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2634.49417, 21.2504, 1.5603261),  # 1
    (-395.77168, 1.0, None),
    (150.0, 50.0, 1.5603261),
    (369.68733, 54.9152, None),
    (179.71446, 34.0868, 1.5603261),  # 5
    (-477.803632, 6.6932, None),
    (88.93816, 50.0, 1.5603261),
    (91.86919, 23.6059, None),
    (-98.63242, 50.0, 1.5603261),
    (-88.50639, 12.0495, None),  # 10
    (-76.47008, 38.6573, 1.5603261),
    (-344.46033, 15.7028, None),
    (-334.92667, 50.0661, 1.5603261),
    (-117.23873, 1.0, None),
    (-395.286603, 43.8716, 1.5603261),  # 15
    (-181.49712, 1.0, None),
    (289.19628, 27.8483, 1.5603261),
    (5892.12201, 12.1517, None),
    (227.01362, 27.157, 1.5603261),
    (3443.763345, 69.0, None),  # 20
    (0.0, -236.5116, "mirror"),
    (107.026046, -12.5, 1.5603261),
    (1144.45984, -50.1326, None),
    (110.85976, -12.5, 1.5603261),
    (213.2482, -26.1588, None),  # 25
    (155.15866, 26.1588, "mirror"),
    (213.2482, 12.5, 1.5603261),
    (110.85976, 50.1326, None),
    (1144.45984, 12.5, 1.5603261),
    (107.026046, 236.5116, None),  # 30
    (0.0, -64.0489, "mirror"),
    (3037.95158, -22.3312, 1.5603261),
    (259.31045, -1.0, None),
    (-470.92323, -24.545, 1.5603261),
    (700.75092, -1.0, None),  # 35
    (-228.28898, -45.9798, 1.5603261),
    (-4362.49907, -1.0, None),
    (-147.00156, -50.0, 1.5603261),
    (-505.438519, -13.1758, None),
    (810.59426, -12.5, 1.5603261),  # 40
    (-96.147375, -40.9252, None),
    (-2113.41076, -12.5, 1.5603261),
    (-144.960906, -16.1803, None),
    (-562.31334, -30.6877, 1.5603261),
    (1126.64825, -80.2339, None),  # 45
    (-3405.414609, -22.6585, 1.5603261),
    (586.42327, -1.0, None),
    (-361.03935, -33.1534, 1.5603261),
    (-3170.02757, -1.0, None),
    (-310.02927, -49.2493, 1.5603261),  # 50
    (809.56583, -9.8682, None),
    (0.0, -5.3722, None),
    (-777.31707, -35.8824, 1.5603261),
    (1312.61222, -1.0007, None),
    (-319.73575, -35.9439, 1.5603261),  # 55
    (3225.49072, -1.0, None),
    (-130.4953, -28.495, 1.5603261),
    (-196.7895749, -1.0, None),
    (-95.22134, -34.3036, 1.5603261),
    (-216.9390336, -1.0, None),  # 60
    (-61.85167, -50.0, 1.5603261),
    (0.0, -1.0, 1.4368163),  # 62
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
out["image"] = focus(lens)
# The patent leaves out the minus sign.
out["m"] = abs(magnification(lens))
out["h"] = None  # this program cannot calculate it
print(json.dumps(out))
