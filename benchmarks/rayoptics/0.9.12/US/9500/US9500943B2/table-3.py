"""Immersion lithography system with 4 mirrors, 4:1, NA 1.2, third example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.306  # nm
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 3.70121e-08, 4.46586e-13, 1.04583e-17, 6.67573e-21, -5.81072e-25, 5.12889e-29),
    8: (0.0, 2.33442e-08, -7.41117e-13, 5.06507e-17, -4.32871e-21, 1.5685e-25, -1.3325e-30),
    11: (0.0, -1.67447e-09, -6.49516e-14, -5.9305e-19, -8.10217e-23, 3.21506e-27, -6.92598e-32),
    14: (0.0, 3.06927e-10, 4.69465e-14, -6.39759e-19, 2.459e-23, -8.28832e-28, 1.58122e-32),
    17: (0.0, 1.03544e-08, -1.28243e-12, -3.97225e-17, -8.03173e-21, 3.90718e-25, 1.64002e-30),
    20: (0.0, 1.00543e-08, -3.32807e-12, -1.38706e-17, 2.64276e-21, 1.41136e-25, -6.70516e-30),
    21: (0.0, -3.94919e-10, 9.50312e-14, -1.02153e-18, -1.2266e-22, 3.11154e-27, -4.99394e-31),
    25: (0.0, -9.13443e-09, -8.61174e-14, 4.52406e-19, -2.29061e-23, 5.86934e-28, -7.10478e-33),
    39: (0.0, 2.66745e-08, -3.15468e-13, 7.16318e-17, 1.41053e-21, -2.22512e-25, 1.68093e-29),
    41: (0.0, 2.45701e-07, 4.19793e-11, 4.83523e-15, 2.02242e-18, -1.59072e-22, 1.41579e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 8.0, 1.5603261),  # 1
    (0.0, 33.0, None),
    (-139.904166, 25.0422, 1.5603261),
    (-163.96521, 1.0, None),
    (355.31617, 60.7391, 1.5603261),  # 5
    (-261.84115, 1.0, None),
    (277.33354, 29.0109, 1.5603261),
    (1091.322, 224.5285, None),
    (-176.61872, 20.0, 1.5603261),
    (-515.6071, 10.4614, None),  # 10
    (-288.265019, -10.4614, "mirror"),
    (-515.6071, -20.0, 1.5603261),
    (-176.61872, -204.5285, None),
    (-1304.972, 518.3706, "mirror"),
    (-517.39842, -241.3807, "mirror"),  # 15
    (-652.07494, 171.3807, "mirror"),
    (795.78552, 20.0, 1.5603261),
    (171.59382, 41.4743, None),
    (-245.94525, 20.0, 1.5603261),
    (196.992321, 95.1415, None),  # 20
    (-394.124394, 28.3218, 1.5603261),
    (-273.72261, 1.0, None),
    (578.31684, 49.6079, 1.5603261),
    (-908.9642, 1.0, None),
    (-3896.964, 23.114, 1.5603261),  # 25
    (-713.30127, 1.0, None),
    (1494.96847, 33.6453, 1.5603261),
    (-1392.26668, 100.2723, None),
    (1382.10341, 24.7691, 1.5603261),
    (-2944133.036, 5.3079, None),  # 30
    (0.0, 6.0869, None),
    (596.9008, 37.1298, 1.5603261),
    (524859.29548, 1.0, None),
    (367.83725, 41.0495, 1.5603261),
    (1341.09674, 1.0, None),  # 35
    (180.61255, 61.4605, 1.5603261),
    (464.28786, 1.0, None),
    (125.76761, 49.2685, 1.5603261),
    (218.215304, 1.0, None),
    (89.27467, 40.3615, 1.5603261),  # 40
    (89.51694, 1.1254, None),
    (79.35451, 37.7011, 1.5603261),
    (0.0, 1.0, 1.43664),  # 43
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
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
