"""US12571995B2/embodiment-11: miniature camera lens, 4 elements, 8.61 mm, f/2.05. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.61 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.016, None),  # 1: stop
    (2.5572, 1.74, (1.545, 56.1)),
    (-6.267, 0.06, None),
    (6.6955, 0.411, (1.614, 25.6)),
    (1.85, 1.0, None),  # 5
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 1.534, None),
    (0.0, 0.527, None),
    (-8.1587, 0.622, (1.686, 18.4)),
    (-4.9749, 0.032, None),  # 10
    (-4.2307, 0.33, (1.544, 56)),
    (-22.1953, 0.492, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.94, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.827283, 3.5251024e-02, -6.78949694e-03, 1.64367185e-03, -2.40218423e-04, 1.66899294e-05, -2.96813217e-07, 0.0, 0.0, 0.0),
    3: (-14.44012, 3.55385205e-03, -1.32612828e-05, 4.78684635e-04, -3.37133992e-04, 8.42440575e-05, -7.34014649e-06, 0.0, 0.0, 0.0),
    4: (5.480658, -7.24137494e-02, 3.21869933e-02, -7.19120725e-03, 2.54164144e-04, 2.59090775e-04, -4.08803611e-05, 0.0, 0.0, 0.0),
    5: (-7.062648, 4.06007344e-02, -5.07536103e-02, 6.23952212e-02, -3.91043729e-02, 1.34119123e-02, -1.84289978e-03, 0.0, 0.0, 0.0),
    9: (-13.16745, -9.22991357e-02, 1.52611941e-01, -4.52698538e-01, 7.74339054e-01, -8.31780968e-01, 5.60231917e-01, -2.27570879e-01, 5.02161382e-02, -4.53662144e-03),
    10: (2.346047, -2.71744213e-01, 7.35950641e-01, -1.2993518e+00, 1.38944957e+00, -9.42161701e-01, 4.07855773e-01, -1.08856976e-01, 1.61281967e-02, -9.90719176e-04),
    11: (4.79861, -2.76512584e-01, 9.03636164e-01, -1.60635514e+00, 1.72965158e+00, -1.19222448e+00, 5.32559369e-01, -1.49706384e-01, 2.40494707e-02, -1.67392674e-03),
    12: (25.61551, -8.64642741e-03, -3.22885328e-03, -3.82288349e-03, -6.68384215e-04, 3.71802041e-03, -2.60561066e-03, 8.58241028e-04, -1.4270437e-04, 9.75576397e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 9, 4: 11}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
