"""Lithography lens with two mirrors on one axis for 157 nm, 6 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 281.857  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.497949, 5.904355e-08, 4.604214e-12, -6.840591e-16, -4.60541e-19, 4.455246e-22, -9.166535e-26),
    2: (3.80252, -2.958077e-08, -4.331805e-13, -3.956055e-17, 1.351662e-20, -3.311509e-24, 2.709386e-28),
    3: (0.0, -1.396795e-08, -2.011294e-13, 9.452577e-19, 3.436796e-22, -1.26417e-26, 1.297626e-31),
    6: (0.0, -5.231213e-09, -3.200408e-13, -7.768341e-18, 3.291916e-22, 2.676252e-27, -1.441611e-31),
    8: (0.0, 2.94864e-08, -6.137758e-12, -5.828601e-16, -1.299053e-19, 1.266056e-23, -2.85933e-27),
    10: (0.0, 1.391954e-07, -1.481745e-11, -9.656666e-16, 2.464643e-20, 6.808416e-24, 2.160253e-27),
    13: (0.0, 9.988863e-08, 1.676874e-11, -3.517423e-16, 1.878125e-19, -1.24298e-23, 4.020013e-28),
    14: (0.0, -1.684369e-09, -1.027341e-11, -6.80787e-16, 4.062904e-19, -4.999088e-23, 2.234236e-27),
    16: (0.0, -1.178575e-07, 4.129293e-12, 4.790552e-15, 8.697392e-19, -4.361816e-22, 6.665268e-26),
    19: (0.0, 1.390299e-08, -3.249927e-10, -4.393543e-14, 1.252755e-16, -7.292427e-20, 1.490664e-23),
    20: (0.0, 2.089833e-07, -3.16911e-10, -5.080159e-14, 1.188278e-16, -6.999891e-20, 1.483259e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-276.517, -185.013, "mirror"),  # 1
    (698.217, 199.972, "mirror"),
    (507.773, 48.488, 1.56),
    (-238.848, 9.987, None),
    (253.725, 25.649, 1.56),  # 5
    (544.261, 258.577, None),
    (-100.183, 10.0, 1.56),
    (-348.125, 108.113, None),
    (-205.877, 10.0, 1.56),
    (-302.653, 9.696, None),  # 10
    (0.0, 11.356, None),
    (388.065, 23.35, 1.56),
    (-153.114, 45.67, None),
    (227.862, 40.204, 1.56),
    (-163.407, 1.004, None),  # 15
    (82.65, 12.336, 1.56),
    (80.232, 7.123, None),
    (118.96, 10.0, 1.56),
    (54.261, 1.597, None),
    (56.346, 44.698, 1.56),  # 20
    (-655.354, 30.0, None),  # 21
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
