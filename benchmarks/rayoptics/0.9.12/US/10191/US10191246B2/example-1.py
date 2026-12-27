"""US10191246B2/example-1: zoom lens, 15 elements, 32.93 to 62.24 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d3, d11, d21, d25, d29
    1: (32.93, 4.12, 0.63, 13.58, 2.11, 1.0, 0.011744),
    2: (45.27, 4.12, 7.56, 6.61, 3.56, 10.85, 0.025035),
    3: (62.24, 4.12, 21.06, 1.73, 4.97, 18.98, -0.00963),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (-0.36085393, -3.9131873e-06, 4.5804164e-06, -3.1297225e-06, 9.4449056e-07, -1.5568669e-07, 1.4171414e-08, -5.7106822e-10, -7.9068908e-12, 1.1114447e-12, 5.8869099e-14, -8.6533992e-15, 3.3406257e-16, -4.5375705e-18),
    15: (1.0444902, -5.2024485e-05, -2.7661214e-06, 7.5084016e-07, 1.2757e-08, -2.0219615e-08, 2.704283e-09, -7.6987177e-11, -1.4247514e-11, 2.249437e-12, -3.0551706e-13, 3.2364995e-14, -1.7933891e-15, 3.8285431e-17),
    16: (-5.8176737, -8.6421047e-06, -1.6968009e-06, 1.3758671e-07, 2.3656995e-07, -4.9230907e-08, 8.3812853e-10, 1.1346146e-09, -1.7021691e-10, 3.7163422e-12, 1.5386536e-12, -1.9495772e-13, 1.0133432e-14, -2.0715032e-16),
    22: (-4.5044309, 7.4535777e-06, -9.1821053e-07, -2.4598177e-08, 2.3689478e-08, 3.742669e-10, -3.6042983e-10, 1.7103438e-13, 6.4767682e-12, -8.0354289e-13, 4.7122771e-14, -1.2339622e-15, -4.4927986e-18, 6.6243103e-19),
    23: (-0.60980294, 1.1844063e-05, -2.2795946e-06, 2.0258403e-07, 4.9969989e-08, -1.4814706e-08, 1.3215336e-09, 8.2362757e-11, -2.5026104e-11, 1.3313954e-12, 6.5305118e-14, -9.6886207e-15, 3.6316399e-16, -4.4122167e-18),
}  # fmt: skip


def rows(d3, d11, d21, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.8512, 1.7, (1.89286, 20.36)),  # 1
        (50.74, 7.9, (1.83481, 42.72)),
        (169.0838, d3, None),
        (91.2814, 1.35, (1.816, 46.62)),
        (20.581, 0.49, (1.51876, 54.04)),  # 5
        (18.5803, 13.26, None),
        (-69.4164, 1.24, (1.54072, 47.23)),
        (34.426, 5.38, (1.85478, 24.8)),
        (-196.2662, 7.2745, None),
        (-39.5658, 1.2, (1.6393, 44.87)),  # 10
        (-103.4169, d11, None),
        (22.2321, 6.08, (1.43875, 94.66)),
        (-49.9058, 1.9073, None),
        (0.0, 3.99, None),  # 14: stop
        (-162.4825, 1.96, (1.58313, 59.38)),  # 15
        (263.076, 2.52, None),
        (0.0, 1.3, (1.69895, 30.13)),
        (51.9325, 3.1846, None),
        (50.4139, 1.42, (1.53172, 48.84)),
        (28.26, 8.26, (1.497, 81.54)),  # 20
        (-20.8423, d21, None),
        (78.5812, 4.85, (1.58313, 59.38)),
        (37.6117, 13.42, None),
        (-17.4832, 1.2, (1.85026, 32.27)),
        (-26.044, d25, None),  # 25
        (-100.9926, 5.27, (1.91082, 35.25)),
        (-47.4212, 25.8035, None),
        (0.0, 3.25, (1.5168, 64.2)),
        (0.0, d29, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
