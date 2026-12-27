"""US12809137B2/example-14: zoom lens, 11 elements, 12.21 to 23.69 mm, f/5.16 to 6.74. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d17, d19, d21
    1: (12.21, 5.16, 18.65, 1.02, 14.16, 10.96),
    2: (17.27, 5.81, 7.66, 4.25, 12.1, 13.55),
    3: (23.69, 6.74, 0.96, 7.91, 4.82, 22.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.4352238e-04, -1.2621186e-06, 4.3160907e-09, 0.0),
    4: (0.0, 1.8003658e-05, -2.1692614e-07, -3.3328091e-08, 3.4281449e-11),
    5: (0.0, -2.8775269e-04, -1.041213e-06, -1.0930508e-08, 1.6329655e-10),
    6: (0.0, -2.8073833e-04, -7.8421313e-07, 1.3066798e-08, -3.8094602e-11),
    7: (0.0, -2.9330193e-04, -1.9971326e-06, -1.6088401e-08, -3.0850278e-09),
    8: (0.0, -2.1988579e-04, -1.6966843e-06, 9.3827963e-09, -2.5648487e-09),
    17: (0.0, 9.0665436e-05, 9.57801e-07, -1.635375e-08, 1.9541e-10),
}  # fmt: skip


def rows(d6, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.0063, 1.4847, (1.48749, 70.24)),  # 1
        (12.5889, 5.9423, None),
        (124.6995, 1.6631, (1.54436, 56.03)),
        (9.6067, 5.8857, None),
        (58.442, 2.7579, (1.66121, 20.35)),  # 5
        (222.1949, d6, None),
        (-73.5027, 2.4999, (1.54436, 56.03)),
        (-14.4329, 6.9965, None),
        (0.0, 2.2789, None),  # 9: stop
        (10.6602, 3.7354, (1.43875, 94.66)),  # 10
        (-8.694, 0.4883, (1.883, 39.22)),
        (37.1113, 1.4517, None),
        (38.7637, 2.403, (1.60342, 38.03)),
        (-9.357, 0.0498, None),
        (-92.9511, 2.4658, (1.52841, 76.45)),  # 15
        (-7.7275, 0.5, (1.72916, 54.68)),
        (-27.2595, d17, None),
        (35.8231, 0.4648, (1.77535, 50.31)),
        (14.4853, d19, None),
        (-13.6641, 0.9998, (1.48749, 70.24)),  # 20
        (-16.4636, d21, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
