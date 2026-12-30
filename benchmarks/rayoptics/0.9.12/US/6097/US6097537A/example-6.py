"""Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 53
EPD = 1.0  # no value depends on it
DISTANCE = 176.024677  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    43: (0.0, -6.19385e-09, 1.20817e-14, -1.9742e-19, -2.95727e-23),
    55: (0.0, 1.74263e-08, 2.04171e-13, 2.68111e-18, 4.77853e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -20.0, "mirror"),  # 1
    (-1788.71639, -33.0, 1.56033),
    (419.30758, -0.0972, None),
    (-268.74569, -40.0, 1.56033),
    (-3732.51475, -132.767922, None),  # 5
    (239.37693, -27.0, 1.56033),
    (244.82836, -0.216094, None),
    (-2548.31604, -25.0, 1.56033),
    (-143.32698, -8.449526, None),
    (-204.9039, -45.0, 1.56033),  # 10
    (272.57153, -0.1, None),
    (327.21563, -17.0, 1.56033),
    (-181.11096, -5.57146, None),
    (-266.20425, -25.0, 1.56033),
    (-1015.69653, -18.6, None),  # 15
    (194.20523, -17.0, 1.56033),
    (997.00876, -6.595016, None),
    (-338.50796, -25.0, 1.56033),
    (-3625.68572, -29.822032, None),
    (222.83295, -18.0, 1.56033),  # 20
    (455.8152, -42.796334, None),
    (295.5043, 42.796334, "mirror"),
    (455.8152, 18.0, 1.56033),
    (222.83295, 29.822032, None),
    (-3625.68572, 25.0, 1.56033),  # 25
    (-338.50796, 6.595016, None),
    (997.00876, 17.0, 1.56033),
    (194.20523, 18.6, None),
    (-1015.69652, 25.0, 1.56033),
    (-266.20425, 5.57146, None),  # 30
    (-181.11096, 17.0, 1.56033),
    (327.21563, 0.1, None),
    (272.57153, 45.0, 1.56033),
    (-204.9039, 8.449526, None),
    (-143.32698, 25.0, 1.56033),  # 35
    (-2548.31604, 0.216094, None),
    (244.82836, 27.0, 1.56033),
    (239.37693, 132.767922, None),
    (-3732.51475, 40.0, 1.56033),
    (-268.74569, 0.0972, None),  # 40
    (419.30758, 33.0, 1.56033),
    (-1788.71639, 322.860627, None),
    (1988.1396, 40.0, 1.56033),
    (-346.17707, 118.096619, None),
    (-314.01518, 21.0, 1.56033),  # 45
    (380.0, 7.483728, None),
    (692.44628, 45.0, 1.56033),
    (-337.77571, 215.9891, None),
    (-792.05453, 24.0, 1.56033),
    (285.31369, 2.593128, None),  # 50
    (316.36067, 56.0, 1.56033),
    (-463.77046, 38.289875, None),
    (0.0, 11.964033, None),
    (233.30662, 25.0, 1.56033),
    (234.22897, 13.010023, None),  # 55
    (255.5255, 45.0, 1.56033),
    (-2621.18382, 12.423981, None),
    (181.15092, 55.0, 1.56033),
    (3385.66441, 57.958719, None),
    (120.2435, 33.0, 1.56033),  # 60
    (683.24154, 5.786488, None),
    (1209.7834, 12.0, 1.56033),
    (174.98798, 0.101872, None),
    (125.78514, 45.0, 1.56033),
    (1885.85548, 6.0, None),  # 65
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
