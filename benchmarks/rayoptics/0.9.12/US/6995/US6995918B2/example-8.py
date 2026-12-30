"""Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 1.670163e-08, -7.56455e-13, 7.64031e-17, -8.895236e-21, 1.090188e-24, -5.939842e-29),
    4: (0.0, -2.210204e-08, 3.615438e-12, -2.715457e-16, 1.987678e-20, -1.063676e-24, 2.691088e-30),
    5: (-1.61289, 2.100848e-08, 2.048446e-13, -9.687279e-17, 9.141985e-21, -5.265028e-25, 1.391005e-29),
    6: (0.0, -2.210204e-08, 3.615438e-12, -2.715457e-16, 1.987678e-20, -1.063676e-24, 2.691088e-30),
    8: (2.782076, 1.10841e-08, 8.595356e-13, -4.263225e-17, -8.502443e-20, 2.574157e-23, -2.657189e-27),
    10: (0.0, -2.210204e-08, 3.615438e-12, -2.715457e-16, 1.987678e-20, -1.063676e-24, 2.691088e-30),
    12: (0.0, 4.440282e-09, -3.62114e-13, 2.360928e-18, 9.305637e-23, -7.57479e-27, 1.413732e-31),
    15: (0.0, -1.135774e-08, -4.288698e-13, 6.421899e-18, -2.225858e-22, 2.852148e-28, 7.381569e-32),
    18: (0.0, 1.483922e-07, 1.741862e-11, 2.79532e-15, 3.49128e-19, 8.679435e-24, 1.093535e-26),
    21: (0.0, 1.354475e-08, -3.828203e-12, -1.671056e-16, 3.582427e-20, -2.719953e-24, 1.131354e-28),
    22: (0.0, -1.099866e-08, -2.113914e-12, -4.900979e-16, 4.480872e-20, 2.024346e-25, -8.88805e-29),
    24: (0.0, -2.754027e-08, -3.324771e-12, 1.073083e-16, 5.780353e-20, -1.09984e-23, 2.651758e-28),
    27: (0.0, -2.478578e-08, 1.119494e-11, -4.674713e-14, 1.755113e-17, -5.370134e-21, 8.559204e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (283.541, 20.452, 1.56),  # 1
    (-1053.836, 121.738, None),
    (387.92, 5.0, 1.56),
    (229.873, 124.483, None),
    (-291.995, -124.483, "mirror"),  # 5
    (229.873, -5.0, 1.56),
    (387.92, -91.603, None),
    (881.192, 91.603, "mirror"),
    (387.92, 5.0, 1.56),
    (229.873, 134.534, None),  # 10
    (1316.372, 24.857, 1.56),
    (-643.793, 0.1, None),
    (290.336, 45.391, 1.56),
    (-3338.651, 27.518, None),
    (268.455, 38.225, 1.56),  # 15
    (708.139, 372.871, None),
    (145.801, 15.0, 1.56),
    (87.306, 105.457, None),
    (0.0, 20.0, None),
    (794.943, 80.807, 1.56),  # 20
    (-245.392, 1.206, None),
    (219.487, 25.203, 1.56),
    (-440.29, 0.297, None),
    (156.783, 20.641, 1.56),
    (3004.077, 0.391, None),  # 25
    (91.029, 52.047, 1.56),
    (147.896, 36.1, None),  # 27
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
