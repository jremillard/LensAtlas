"""US9122044B2/example-10: zoom lens, 12 elements, 16.52 to 48.66 mm, f/3.59 to 5.62. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d21, d25
    1: (16.52, 3.59, 0.7, 14.56, 2.2, 2.395839),
    2: (28.03, 4.54, 8.54, 7.73, 13.36, 2.393284),
    3: (48.66, 5.62, 22.04, 3.43, 24.95, 2.374278),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 1.3261466e-04, -5.4682543e-04, 1.3565342e-04, -1.4185107e-05, 9.5421085e-08, 5.9631616e-08, 3.1386593e-09, -1.3822195e-10, -3.4107461e-11, -3.4036975e-12, -1.2451233e-13, 4.847138e-15, 1.7134692e-15, 2.5051251e-16, 1.1358833e-18, 4.3278274e-18, 2.4800382e-19, -7.3205718e-20),
    7: (0.0, -3.253596e-04, -2.5379984e-04, 4.8091827e-05, -9.3857983e-07, -6.6624311e-07, 9.8143733e-09, 8.359964e-09, 6.4321867e-10, -2.7310772e-11, -1.1959289e-11, -1.4007516e-12, -3.9869227e-14, 9.8853248e-15, 2.1174214e-15, 1.7756233e-16, -3.9729409e-18, -2.1787272e-18, -3.7402136e-20),
    11: (0.0, 2.6294284e-05, -1.163771e-04, 3.9422076e-05, -8.9945096e-06, -1.9079783e-06, 9.1846164e-07, -1.0148435e-07, 3.0613861e-09, -8.9251715e-10, 1.5660735e-11, 2.7910491e-11, 2.3779804e-12, -6.1234031e-13, -1.0624393e-13, -1.1791378e-14, 2.6975712e-15, 1.1329425e-15, -1.2948261e-16),
    12: (0.0, 1.9526224e-05, 3.7582449e-05, -5.7284888e-05, 2.745855e-05, -5.8809212e-06, 2.6764805e-07, -6.842107e-09, 1.9828373e-08, -3.2761969e-10, -5.0392516e-10, -7.4083489e-11, 6.929351e-12, 6.0015653e-12, -8.0969893e-13, -1.6735466e-14, -4.3695473e-16, 1.4359945e-15, -8.1457656e-17),
    16: (0.0, -1.8360679e-04, 1.9368904e-04, -3.5237961e-05, 2.0859307e-06, 6.4568744e-07, 4.9544239e-08, -7.8058311e-09, -2.988746e-09, -4.4086247e-10, -1.6646737e-11, 9.5996e-12, 3.1905268e-12, 5.4270137e-13, 4.1092155e-14, -8.1318557e-15, -4.0481586e-15, -6.7263597e-16, 1.1996698e-16),
    17: (0.0, 2.5717863e-06, 1.2010679e-04, -1.5429248e-05, 9.5831263e-07, 3.8362823e-08, 2.3179864e-08, 5.7935754e-09, 7.3191964e-10, -1.990219e-11, -3.5193428e-11, -9.9287205e-12, -1.7170673e-12, -1.3544163e-13, 2.7232681e-14, 1.5276751e-14, 3.5691419e-15, 2.8689331e-16, -1.6672489e-16),
}  # fmt: skip


def rows(d3, d9, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.7584, 1.36, (1.92286, 18.9)),  # 1
        (35.396, 5.2, (1.83481, 42.73)),
        (172.509, d3, None),
        (45.6995, 1.0, (1.883, 40.76)),
        (10.3829, 6.2, None),  # 5
        (-79.1957, 1.05, (1.58063, 59.15)),
        (24.5916, 0.13, None),
        (18.6905, 2.5, (1.94595, 17.98)),
        (42.1169, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (21.8562, 2.67, (1.80348, 40.44)),
        (-89.2045, 1.87, None),
        (0.0, 0.71, (1.8, 29.84)),
        (13.4916, 4.79, (1.497, 81.54)),
        (-13.4916, 2.51, None),  # 15
        (-65.5278, 1.0, (1.58063, 59.15)),
        (43.5543, 5.2, None),
        (52.6806, 3.1, (1.618, 63.33)),
        (-29.4392, 3.6, None),
        (-18.0675, 0.8, (1.53172, 48.84)),  # 20
        (0.0, d21, None),
        (0.0, 2.8, (1.71299, 53.87)),
        (-60.062, 11.95, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
