"""Projection zoom lens with an image inside, 23 elements, 1 to 1.6 mm, f/2 to 2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.05  # no value depends on it

POSITIONS = {  # d18, d22, d29, d31, d41
    1: (2.73, 5.53, 7.21, 0.95, 1.21),
    2: (3.07, 5.93, 3.84, 1.54, 3.25),
    3: (3.17, 6.46, 1.35, 1.86, 4.78),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.86225086, -0.02124410000509, 0.08764219871997, -0.0296181933908, -0.00316251899921, 0.003889121053843, -0.0004100149445724, -0.0002356125841238, 5.931901072922e-05, 5.062111469547e-06, -3.104882722377e-06, 1.194071892928e-07, 7.848426453737e-08, -8.708704494185e-09, -8.242371039062e-10, 1.721842289987e-10, -1.069754328649e-12, -1.192856240471e-12, 5.996030066454e-14),
    2: (-0.545769813, -0.01131911451977, 0.05232391445587, -0.003394137518277, -0.009847450744338, 0.002398248157358, 0.000560867855731, -0.0002082604470428, -2.651170150092e-05, 1.286670079869e-05, 5.746901665485e-07, -4.792073465961e-07, -5.243381607092e-09, 1.261389736187e-08, -3.353342052583e-10, -1.828152656482e-10, 9.301290007919e-12, 1.262525129507e-12, -9.242071577295e-14),
    17: (0.0, 0.00486544984503, -0.001789268494798, 0.008770735093505, -0.004518130786907, 0.002953875441579, -0.001463979339708, -0.001373699993943, 0.001596739732286, -1.249106295801e-05, -0.0004924127713612, 0.0001232157189095, 6.069362516088e-05, -2.679620837074e-05, -2.136206996726e-06, 2.289940000656e-06, -1.424848015339e-07, -7.114255618001e-08, 9.541825607264e-09),
    18: (0.0, 0.003048546422776, 0.007577862270575, -0.002336402318057, 0.003298375264222, 0.00302832455344, -0.005018921954912, 0.0005135977479058, 0.001751173796111, -0.0005432702545374, -0.0003208259897434, 0.0001573663159033, 2.539930047512e-05, -2.194164172319e-05, 2.553746358019e-07, 1.480944987261e-06, -1.496379132831e-07, -3.871518264486e-08, 5.957421151799e-09),
}  # fmt: skip


def rows(d18, d22, d29, d31, d41):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-2.6587, 0.7462, 1.53158),  # 1
        (-4.7136, 0.5659, None),
        (7.4194, 0.5499, 1.5168),
        (3.3194, 1.1485, None),
        (9.3948, 0.2546, 1.5168),  # 5
        (1.9682, 2.4689, None),
        (-2.0853, 0.5206, 1.72916),
        (-2.4975, 0.0377, None),
        (176.4636, 2.2635, 1.80809),
        (-4.6868, 0.4548, None),  # 10
        (8.4248, 1.4679, 1.43875),
        (-3.7853, 0.2074, 1.84666),
        (-5.4932, 0.0376, None),
        (-29.6049, 0.2075, 1.84666),
        (3.8537, 1.9954, 1.497),  # 15
        (-6.4804, 0.0377, None),
        (-22.4475, 0.6364, 1.51007),
        (-8.8977, d18, None),
        (7.1981, 2.0199, 1.72916),
        (-22.1354, 0.7308, None),  # 20
        (-8.4758, 0.2263, 1.62299),
        (-34.1752, d22, None),
        (-9.5394, 0.283, 1.5168),
        (11.5832, 0.655, None),
        (50.478, 1.9884, 1.80518),  # 25
        (-8.4979, 0.0378, None),
        (6.8345, 2.6801, 1.8061),
        (-8.9039, 0.4124, 1.72825),
        (5.3956, d29, None),
        (12.0487, 0.6586, 1.83481),  # 30
        (-28.1445, d31, None),
        (3.9676, 0.7343, 1.7725),
        (52.2513, 0.1903, 1.60342),
        (2.6537, 0.5988, None),
        (0.0, 1.4811, None),  # 35
        (-3.0264, 0.1886, 1.85478),
        (-83.2438, 0.0378, None),
        (87.646, 0.8872, 1.53775),
        (-3.3621, 1.2437, None),
        (16.5131, 1.0194, 1.43875),  # 40
        (-6.2547, d41, None),
        (8.9898, 0.8252, 1.80809),
        (-166.2262, 1.8864, None),
        (0.0, 4.716, 1.51633),
        (0.0, 0.0943, None),  # 45
        (0.0, 0.5659, 1.48749),
        (0.0, 0.028, None),  # 47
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
