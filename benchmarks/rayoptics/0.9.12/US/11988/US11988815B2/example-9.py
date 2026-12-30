"""Miniature camera lens, 5 elements, 2.81 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (2.927928, -0.0870777, 0.5213086, -7.572974, 48.42113, -176.1534, 367.9086, -416.3666, 206.4688, -13.50499),
    3: (0.0, -0.1056914, 0.1487505, -3.161001, 21.65962, -87.45285, 209.1941, -293.6265, 223.932, -71.77253),
    4: (0.0, -0.2241316, 1.27297, -8.856455, 31.69996, -67.94046, 85.10355, -59.50615, 21.75801, -3.891827),
    5: (0.0, -0.07704442, -1.364826, 10.7071, -45.89723, 115.772, -180.1288, 169.3304, -87.57457, 18.99342),
    6: (0.0, -0.3514147, -0.9680265, 11.19098, -43.35726, 95.72261, -131.9577, 113.4963, -55.64427, 11.78876),
    7: (0.0, -0.09789131, -0.6700198, 3.107069, -7.678988, 11.31293, -10.09723, 5.424784, -1.628824, 0.21155),
    8: (0.0, 0.3735296, -0.5507401, 0.5912107, -0.6405217, 0.5380793, -0.2958975, 0.09879352, -0.01815794, 0.001410405),
    9: (0.0, 0.4182756, -0.1122066, -0.1794801, 0.1296539, 0.005595756, -0.0376366, 0.01679014, -0.003172444, 0.0002297568),
    10: (-1.08695, 0.6368862, -0.9744002, 0.9245234, -0.6366663, 0.304543, -0.09523383, 0.01821908, -0.001917337, 8.468092e-05),
    11: (0.0, 0.432113, -0.4982682, 0.321513, -0.1472398, 0.05044307, -0.01252071, 0.002056117, -0.0001947662, 7.946645e-06),
    12: (-1.826914, -0.1363414, -0.005326182, 0.05010111, -0.03520124, 0.01225101, -0.002405929, 0.0002710834, -1.640353e-05, 4.14524e-07),
    13: (-2.107284, -0.1612274, 0.08470234, -0.03057842, 0.007401953, -0.001268143, 0.0001585019, -1.365302e-05, 6.990766e-07, -1.55807e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.067, None),  # 1
    (2.091, 0.4544, 1.535),
    (9.0108, 0.294, None),
    (52.61, 0.4555, 1.535),
    (-4.1623, 0.3137, None),  # 5
    (-1.3317, 0.2723, 1.671),
    (-2.8499, 0.05, None),
    (80.832, 0.5434, 1.544),
    (-1.9285, 0.0508, None),
    (0.0, 0.386, 1.535),  # 10
    (0.0, 0.1853, None),
    (0.8926, 0.4072, 1.614),
    (0.6745, 0.7633, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.1001, None),  # 15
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
