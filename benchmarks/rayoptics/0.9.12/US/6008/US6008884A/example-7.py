"""US6008884A, example 7: lens for printing chips with ultraviolet light, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    16: (-0.080829, 2.5783e-09, -6.23179e-13, -1.03089e-18, 2.54598e-22, 0.0, 0.0, 0.0),
    34: (-0.091698, -1.62846e-08, -9.80291e-13, 2.03271e-17, 1.78089e-21, 0.0, 0.0, 0.0),
    37: (-6.872295, 4.13563e-10, 1.66773e-13, 1.44211e-18, 1.94986e-22, -4.32989e-28, 1.97137e-31, -7.35338e-37),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-394.79113, 18.0, 1.50839),  # 1
    (316.86963, 3.432096, None),
    (385.17199, 23.97142, 1.50839),
    (-332.08412, 0.5, None),
    (385.76588, 23.018363, 1.50839),  # 5
    (-462.41329, 0.5, None),
    (261.83315, 24.873425, 1.50839),
    (-662.07882, 0.5, None),
    (217.44326, 26.470552, 1.50839),
    (130.19538, 18.160493, None),  # 10
    (577.89686, 13.0, 1.50839),
    (151.58758, 21.170084, None),
    (-399.45469, 13.0, 1.50839),
    (213.9737, 23.645709, None),
    (-198.33421, 13.0, 1.50839),  # 15
    (596.96132, 28.357042, None),
    (-145.18221, 13.0, 1.50839),
    (-662.45369, 12.854593, None),
    (-556.70481, 27.433961, 1.50839),
    (-204.71209, 0.5, None),  # 20
    (-1365.1524, 34.520424, 1.50839),
    (-251.4553, 0.5, None),
    (16097.83839, 39.574978, 1.50839),
    (-310.66803, 0.5, None),
    (443.70292, 39.230416, 1.50839),  # 25
    (-946.94062, 0.5, None),
    (322.23157, 38.264073, 1.50839),
    (-5486.68682, 0.5, None),
    (217.2246, 34.776707, 1.50839),
    (799.91884, 18.173304, None),  # 30
    (12387.52204, 13.0, 1.50839),
    (125.69696, 61.545246, None),
    (-192.59778, 13.177083, 1.50839),
    (191.97054, 68.673889, None),
    (-173.96143, 23.724806, 1.50839),  # 35
    (-1430.00455, 12.091296, None),
    (-518.50264, 25.875, 1.50839),
    (-213.41585, 0.500095, None),
    (0.0, 12.65, None),
    (1394.83283, 38.762785, 1.50839),  # 40
    (-348.55455, 0.514756, None),
    (589.68098, 49.37387, 1.50839),
    (-363.24607, 18.952009, None),
    (-261.91151, 21.961806, 1.50839),
    (-400.0, 0.5, None),  # 45
    (380.51168, 35.0, 1.50839),
    (2500.0, 0.5, None),
    (255.67104, 35.0, 1.50839),
    (850.67403, 0.5, None),
    (175.0, 33.349227, 1.50839),  # 50
    (354.54268, 0.5, None),
    (147.57414, 30.804902, 1.50839),
    (309.21683, 8.726274, None),
    (550.0, 13.0, 1.50839),
    (92.71485, 21.778859, None),  # 55
    (94.51983, 75.002069, 1.50839),
    (660.56474, 12.598236, None),  # 57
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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
