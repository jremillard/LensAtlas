"""Projection zoom lens with an image inside, 23 elements, 1 to 1.7 mm, f/2 to 2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.05  # no value depends on it

POSITIONS = {  # d18, d22, d29, d31, d39, d41
    1: (2.72, 5.62, 7.64, 0.49, 1.51, 1.18),
    2: (3.05, 5.89, 4.34, 1.14, 1.34, 3.39),
    3: (3.21, 6.51, 1.11, 1.53, 1.18, 5.61),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.870514486, -0.02009485982429, 0.08881356849107, -0.02979451104551, -0.003332085100953, 0.00390543821272, -0.0003907003169112, -0.0002368968228919, 5.753668024369e-05, 5.249664839984e-06, -3.009678215361e-06, 1.042573653408e-07, 7.595857334399e-08, -8.1172781339e-09, -8.026653339325e-10, 1.611473189123e-10, -7.828700724988e-13, -1.113343565774e-12, 5.509540547227e-14),
    2: (-0.597511019, -0.01000152399728, 0.052796122063, -0.003038662066643, -0.009936772523269, 0.002275900340662, 0.0006033803705512, -0.0002017825774656, -3.07882944749e-05, 1.289839561971e-05, 8.044835142536e-07, -5.036554762388e-07, -1.077180177866e-08, 1.367989434266e-08, -2.868732683177e-10, -2.040495214554e-10, 9.943347391486e-12, 1.40949546287e-12, -1.020868101373e-13),
    17: (0.0, 0.004158808237247, 0.001587715217535, 0.0072909632047, -0.002992440479795, 0.001995331155634, -0.001745164724874, -0.0005452128577965, 0.001262371369235, -0.0001715074348217, -0.0003392962103692, 0.0001127611918081, 3.691647700319e-05, -2.038153271646e-05, -8.418435514567e-07, 1.589724877385e-06, -1.215177589821e-07, -4.628056028654e-08, 6.482737283984e-09),
    18: (0.0, 0.002569311585004, 0.009795437793407, -0.00134790176724, 0.001878180632659, 0.003598194719114, -0.004641349475515, 0.0001581495645079, 0.001722561564088, -0.0004396637129466, -0.0003355408991431, 0.0001418289800022, 2.963012781279e-05, -2.081200081891e-05, -1.882392566827e-07, 1.44927744613e-06, -1.296575443695e-07, -3.867895755538e-08, 5.650504857912e-09),
}  # fmt: skip


def rows(d18, d22, d29, d31, d39, d41):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-2.5914, 0.6798, 1.53158),  # 1
        (-4.4029, 0.6308, None),
        (6.5189, 0.3778, 1.5168),
        (3.1512, 1.3252, None),
        (9.9701, 0.2545, 1.5168),  # 5
        (1.9809, 2.5214, None),
        (-2.1339, 0.5196, 1.72916),
        (-2.5283, 0.0377, None),
        (183.7333, 2.2631, 1.80809),
        (-4.7626, 0.5648, None),  # 10
        (8.5038, 1.4898, 1.43875),
        (-3.7138, 0.2073, 1.84666),
        (-5.2922, 0.0377, None),
        (-29.9071, 0.2074, 1.84666),
        (3.8526, 1.9348, 1.497),  # 15
        (-6.9413, 0.0377, None),
        (-33.2208, 0.6404, 1.51007),
        (-10.0214, d18, None),
        (6.8748, 2.0915, 1.72916),
        (-20.9906, 0.6712, None),  # 20
        (-8.6661, 0.2262, 1.62299),
        (-70.8494, d22, None),
        (-8.4623, 0.5657, 1.5168),
        (12.3123, 0.6298, None),
        (50.1231, 1.7563, 1.80518),  # 25
        (-8.2571, 0.0377, None),
        (7.1694, 2.6531, 1.8061),
        (-8.5721, 0.3038, 1.72825),
        (5.7776, d29, None),
        (13.3555, 0.708, 1.83481),  # 30
        (-29.1233, d31, None),
        (3.9716, 0.9266, 1.7725),
        (-47.2607, 0.1918, 1.60342),
        (2.6396, 1.0319, None),
        (0.0, 1.2827, None),  # 35
        (-3.0313, 0.1996, 1.85478),
        (-97.2714, 0.0378, None),
        (86.2112, 0.8922, 1.53775),
        (-3.4137, d39, None),
        (16.7632, 1.0976, 1.43875),  # 40
        (-6.6766, d41, None),
        (8.6932, 0.8513, 1.80809),
        (-372.1704, 1.8859, None),
        (0.0, 4.7147, 1.51633),
        (0.0, 0.0943, None),  # 45
        (0.0, 0.5658, 1.48749),
        (0.0, 0.0302, None),  # 47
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
