"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.25  # no value depends on it

POSITIONS = {  # d26, d29, d46, d51
    1: (92.16, 7.71, 8.48, 0.025),
    2: (86.21, 9.73, 12.41, 0.025),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21
    1: (-1.76148269, 1.025578e-15, 0.0010776928, -0.0003324148, 5.1521522e-05, -4.5889038e-06, 2.2633579e-07, -3.6457605e-09, -2.3544149e-10, 1.5052933e-11, -2.2888691e-13, -8.1703797e-15, 3.8747535e-16, -3.2448297e-18, -1.3415989e-19, 3.5422683e-21, -1.2435204e-23, -6.1915231e-25, 9.2895887e-27, -4.1542177e-29),
    2: (-1.034882007, -2.2668122e-16, 0.0014108492, -0.00051608863, 9.1416396e-05, -8.9373599e-06, 4.3873503e-07, -1.106375e-09, -1.093823e-09, 5.1175671e-11, -2.9849639e-14, -6.9510451e-14, 1.9022515e-15, 1.6581357e-17, -1.6413962e-18, 2.0700441e-20, 3.0775244e-22, -9.9548623e-24, 7.4676146e-26, -5.0135179e-29),
    23: (0.0, -1.3850655e-19, 7.4549149e-05, -2.0844729e-06, -8.3685531e-07, 2.31561e-08, 1.3621713e-08, -7.4103816e-10, -1.0788162e-10, 8.5805136e-12, 3.7664033e-13, -4.5380655e-14, -3.5690287e-16, 1.2304069e-16, -1.1531411e-18, -1.6719998e-19, 3.2034138e-21, 9.0460215e-23, -2.2926396e-24, 0.0),
    24: (0.0, -1.9965248e-19, 6.9019279e-05, 4.1130489e-06, -1.6012262e-06, 2.2202164e-08, 2.1888583e-08, -1.3547728e-09, -1.1854003e-10, 1.2144178e-11, 2.2073976e-13, -4.9265815e-14, 3.1631819e-16, 1.0378352e-16, -1.9552548e-18, -1.1009017e-19, 2.8969028e-21, 4.6229143e-23, -1.4496673e-24, 0.0),
}  # fmt: skip


def rows(d26, d29, d46, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-32.5278, 5.6, 1.53158),  # 1
        (-403.8257, 3.5954, None),
        (48.4465, 1.8, 1.7725),
        (23.3214, 5.1653, None),
        (35.1492, 1.25, 1.84666),  # 5
        (18.1194, 4.6972, None),
        (31.109, 1.1, 1.7725),
        (14.1635, 16.7517, None),
        (-19.918, 6.8585, 1.48749),
        (-72.3758, 0.4322, None),  # 10
        (-48.424, 7.5285, 1.51742),
        (-31.0219, 2.4325, None),
        (85.3382, 2.2644, 1.80518),
        (-385.6206, 1.7376, None),
        (0.0, 11.4429, 1.77249),  # 15
        (-57.8548, 42.5973, None),
        (53.9468, 10.7997, 1.497),
        (-29.7375, 1.3, 1.84666),
        (-70.9783, 3.2779, None),
        (0.0, 1.25, 1.84666),  # 20
        (24.7565, 15.0202, 1.59282),
        (-49.8499, 2.7991, None),
        (-102.2553, 4.0, 1.51633),
        (-55.2397, 33.0467, None),
        (74.9759, 7.4033, 1.92286),  # 25
        (-1271.2539, d26, None),
        (70.1257, 1.0, 1.92286),
        (23.7435, 8.5091, 1.90366),
        (-138.7615, d29, None),
        (49.9472, 0.9, 1.883),  # 30
        (15.9786, 0.2747, None),
        (16.5646, 5.4096, 1.53172),
        (-605.5667, 10.387, None),
        (0.0, 3.5869, None),
        (85.7355, 3.8, 1.497),  # 35
        (-23.919, 3.7414, None),
        (-37.9338, 1.1957, 1.7725),
        (-70.7655, 0.4397, None),
        (-42.2353, 2.8583, 1.92286),
        (-118.8612, 3.9127, None),  # 40
        (-21.6527, 1.0, 1.90366),
        (94.665, 1.4242, None),
        (-258.5646, 4.4648, 1.92286),
        (-32.111, 0.4009, None),
        (87.274, 7.2983, 1.497),  # 45
        (-28.4244, d46, None),
        (301.9875, 3.8714, 1.90366),
        (-85.3603, 12.72, None),
        (0.0, 23.0, 1.51633),
        (0.0, 3.0, 1.48749),  # 50
        (0.0, d51, None),  # 51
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
