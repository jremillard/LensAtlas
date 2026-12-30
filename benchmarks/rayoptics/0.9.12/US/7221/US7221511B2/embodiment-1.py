"""Zoom lens, 19 elements, 1 to 11.4 mm, f/1.96 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d15, d25, d30, d36
    1: (0.167, 6.537, 1.078, 0.219, 0.900326),
    2: (4.147, 2.557, 0.503, 0.795, 0.899688),
    3: (5.966, 0.739, 1.131, 0.167, 0.899064),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    20: (-613.7104424, 0.0008864359979, -0.007182359564, -0.0009369618262, 0.002236239791, 0.000622599914, -0.002985503169, -0.001877205846, -0.0001674203928, -0.0002474784532, 0.002236456725, 0.003721788615, -0.0009341461473, -0.0043087908, 0.002131074794, -0.001360750974, 0.003018975037, -0.00386295042, 0.001801826497),
    29: (-0.6545922972, -0.0008299570098, -0.003057684745, -0.0008034111314, -6.424884378e-05, 7.03416024e-05, 5.92192325e-05, 2.423641751e-05, -4.899233968e-06, -2.088191304e-05, -2.381460632e-05, -1.871152898e-05, -8.722171808e-06, 9.809653061e-07, 8.479256214e-06, 1.104979025e-05, 9.046807969e-06, 2.083460367e-06, -8.433700594e-06),
}  # fmt: skip


def rows(d7, d15, d25, d30, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (51.9958, 0.335, 1.855037),  # 1
        (10.9145, 1.492, 1.498457),
        (-56.0362, 0.017, None),
        (10.4753, 1.087, 1.796374),
        (57.3652, 0.017, None),  # 5
        (7.9823, 0.838, 1.778184),
        (15.2459, d7, None),
        (21.8785, 0.134, 1.88814),
        (1.8453, 0.91, None),
        (-7.8014, 0.841, 1.85889),  # 10
        (-2.0364, 0.136, 1.79391),
        (5.0171, 0.017, None),
        (3.0997, 0.876, 1.51704),
        (-4.7295, 0.14, 1.885095),
        (-11.816, d15, None),  # 15
        (0.0, 0.546, None),
        (-13.7727, 0.134, 1.540205),
        (2.5654, 0.522, 1.858888),
        (-33.4774, 0.084, None),
        (30.8103, 0.268, 1.694165),  # 20
        (5.6689, 0.421, None),
        (4.2238, 0.561, 1.50163),
        (-3.1531, 0.25, None),
        (-3.6528, 0.134, 1.858879),
        (12.5789, d25, None),  # 25
        (-35.0351, 0.135, 1.796869),
        (6.9329, 0.4, 1.651865),
        (-5.3959, 0.017, None),
        (4.9855, 0.495, 1.555713),
        (-4.2934, d30, None),  # 30
        (-3.1364, 0.134, 1.886789),
        (-3.7372, 0.322, 1.885221),
        (-3.3216, 0.084, None),
        (0.0, 4.017, 1.607181),
        (0.0, 0.845, 1.51825),  # 35
        (0.0, d36, None),  # 36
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
