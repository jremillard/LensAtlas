"""Projection lens with an image inside, 17 elements, 1 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-12.7295674, 0.0142973136, -0.000348133676, -0.000681716848, 0.000214592422, -1.59249717e-05, -5.0276077e-06, 9.77912533e-07, 3.34914085e-08, -1.92985707e-08, 5.42960143e-10, 1.7267863e-10, -9.88585483e-12, -5.96322667e-13, 4.46673717e-14),
    2: (-1.000000074, 0.0347410432, -0.0380851717, 0.0458510213, -0.03838609, 0.0222255272, -0.00912498681, 0.00271211505, -0.000590895995, 9.44996338e-05, -1.09656157e-05, 8.9771574e-07, -4.91123449e-08, 1.60995958e-09, -2.38994418e-11),
    9: (0.0, 0.0, -0.020810664, 0.0, 0.00023576631, 0.0, 0.00038640385, 0.0, -2.95361976e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, -0.0180527659, 0.0, -2.66597117e-05, 0.0, 0.000555469832, 0.0, -6.28445237e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-15.9483756, -0.0291220559, 0.070764807, -0.0604411405, 0.00231051346, 0.0335055933, -0.01871918, -0.00368058266, 0.00608298549, -0.000973321451, -0.000660937158, 0.000235493607, 1.01171525e-05, -1.36041129e-05, 1.52978361e-06),
    20: (-3.77603303, -0.0345925783, 0.0789817388, -0.0542642498, -0.000998905041, 0.0245535392, -0.00922986563, -0.00381079068, 0.00263722174, 0.000194537355, -0.000348179138, 2.17923204e-05, 1.9043883e-05, -2.23448605e-06, -1.89943764e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.1529, 0.6704, 1.53158),  # 1
    (202.6841, 1.9082, None),
    (12.1688, 0.4125, 1.58913),
    (4.1181, 0.8886, None),
    (7.6004, 0.289, 1.8919),  # 5
    (3.1818, 0.6434, None),
    (5.448, 0.2309, 1.71299),
    (2.6068, 1.1065, None),
    (3.5711, 0.4393, 1.58573),
    (3.3074, 1.3408, None),  # 10
    (0.0, 3.486, 1.56883),
    (0.0, 0.2682, None),
    (6.7031, 1.8088, 1.7725),
    (-5.072, 0.2682, 1.7552),
    (-10.8641, 2.111, None),  # 15
    (6.5098, 1.8446, 1.497),
    (-3.2822, 0.2384, 1.84666),
    (-8.7186, 3.023, None),
    (-5.0235, 0.5702, 1.6935),
    (-2.9243, 8.8304, None),  # 20
    (-16.4234, 1.3992, 1.7725),
    (-7.8528, 13.6196, None),
    (141.8523, 0.9549, 1.8061),
    (-23.9609, 13.6374, None),
    (3.7454, 0.4792, 1.51742),  # 25
    (4.7184, 5.6704, None),
    (-3.4646, 0.2025, 1.85478),
    (13.3888, 0.0205, None),
    (14.837, 1.0369, 1.497),
    (-4.7243, 0.0054, None),  # 30
    (20.1826, 1.4799, 1.497),
    (-7.1576, 3.8801, None),
    (19.1501, 0.9792, 1.89286),
    (-25.5787, 3.0838, None),
    (0.0, 11.7989, 1.51633),  # 35
    (0.0, 0.0, None),  # 36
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
