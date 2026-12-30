"""Lithography lens with two concave mirrors and a small flat mirror for 193 nm, NA 0.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 30.875  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.3970695, -2.6020123e-10, -5.0990706e-16, 1.6336221e-20, -3.0639961e-25, 7.5079931e-30),
    10: (-0.3447434, 2.6702455e-12, -2.3265643e-16, -1.4316566e-20, 3.8030308e-25, -5.0351442e-30),
    19: (0.0, -1.4138791e-10, 3.3135025e-13, -1.9295018e-16, 5.8356675e-20, -6.0006468e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (368.2845, 18.525, 1.55),  # 1
    (-1242.249, 14.82, None),
    (105.3077, 18.525, 1.55),
    (95.271, 24.0, None),
    (-193.5764, 18.525, 1.55),  # 5
    (-297.8511, 819.5419, None),
    (0.0, 147.58, None),
    (-497.8865, -322.6028, "mirror"),
    (0.0, 323.1437, "mirror"),
    (-478.3385, -323.1437, "mirror"),  # 10
    (0.0, -137.0957, None),
    (-286.1025, -17.29, 1.55),
    (-5762.304, -1.1115, None),
    (-148.028, -13.2727, 1.55),
    (-193.7651, -1.231, None),  # 15
    (-138.6282, -32.6773, 1.55),
    (-211.4544, -19.76, None),
    (428.6247, -23.9077, 1.55),
    (603.1213, -7.41, None),
    (146.6552, -11.115, 1.55),  # 20
    (156.9977, -2.7341, None),
    (-287.1838, -22.3328, 1.55),
    (471.6131, -0.6175, None),
    (-101.1013, -21.7, 1.55),
    (-141.732, -0.6175, None),  # 25
    (-132.0143, -21.7, 1.55),
    (0.0, -4.0, None),  # 27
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
