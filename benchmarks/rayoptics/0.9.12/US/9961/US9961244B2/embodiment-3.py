"""US9961244B2/embodiment-3: camera lens, 7 elements, 7.76 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.76 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.8, (1.606, 43.7)),  # 1
    (6.704, 2.22, None),
    (8.244, 2.71, (1.564, 60.7)),
    (-31.646, 0.57, None),
    (0.0, -0.47, None),  # 5: stop
    (6.53, 2.36, (1.729, 54.7)),
    (64.295, 2.42, None),
    (-8.062, 0.8, (1.762, 26.5)),
    (4.329, 3.77, (1.804, 46.5)),
    (-10.45, 0.1, None),  # 10
    (5.909, 0.839, (1.639, 23.5)),
    (4.348, 0.514, None),
    (2.39, 0.7, (1.535, 55.7)),
    (2.357, 1.0, None),
    (0.0, 0.7, (1.517, 64.2)),  # 15
    (0.0, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-2.421, -5.1913e-03, 9.9875e-04, -5.7914e-04, 1.0688e-04, -1.2067e-05, 5.6073e-07),
    12: (-23.785, 2.37e-03, -1.1898e-03, -7.0983e-05, 1.4458e-05, -4.3378e-07, 2.184e-18),
    13: (-6.2139, -1.3606e-02, -1.3581e-03, 3.6059e-04, -1.6618e-05, 4.589e-10, 4.7179e-17),
    14: (-4.2672, -1.3837e-02, -2.3148e-04, 1.801e-04, -9.4221e-06, -4.5816e-12, -4.3678e-18),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11, 7: 13}  # number: front surface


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
