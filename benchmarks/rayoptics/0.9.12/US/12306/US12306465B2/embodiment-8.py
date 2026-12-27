"""US12306465B2/embodiment-8: miniature camera lens, 5 elements, 6.17 mm, f/1.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.17 / 1.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.422, None),  # 1: stop
    (6.09, 1.848, (1.544, 56)),
    (6.0615, 0.562, None),
    (-19.1883, 1.0, (1.713, 12.4)),
    (189.741, 0.37, None),  # 5
    (3.4232, 2.655, (1.744, 44.8)),
    (-30.5389, 0.319, None),
    (-3.1216, 1.0, (1.66, 20.4)),
    (-7.6231, 0.1, None),
    (3.0609, 1.415, (1.731, 40.5)),  # 10
    (3.2837, 0.982, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.967, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.77885, -2.34823e-03, -6.02322e-05, 3.34579e-06, -1.12198e-06, -6.4871e-08, 0.0),
    3: (-12.181, -1.61695e-03, -6.50826e-04, 4.53027e-05, -3.67063e-06, 1.0509e-07, 0.0),
    4: (22.6421, -5.18382e-04, -5.87335e-04, 8.79557e-05, -5.34013e-06, 9.67999e-08, 0.0),
    5: (50.0, -4.10634e-03, -2.67111e-04, 7.69259e-05, -5.06885e-06, 9.70349e-08, 0.0),
    6: (-1.03977, -3.40438e-03, 2.93929e-04, -3.21158e-05, 8.79355e-07, 5.35176e-09, 0.0),
    7: (48.5149, -2.11082e-03, 1.80902e-04, -1.32922e-05, 5.98695e-07, 1.50965e-09, 0.0),
    8: (-7.55336, 8.63389e-03, -4.52053e-04, -4.37924e-06, 1.88939e-06, -8.88243e-08, 2.20989e-09),
    9: (-50.0, 1.70535e-02, -1.73794e-04, 1.09058e-04, -2.49983e-05, 8.24004e-07, 2.51355e-08),
    10: (-0.673154, -9.39669e-03, -2.27836e-04, 3.0227e-04, -7.31518e-05, 7.65641e-06, -3.17343e-07),
    11: (-4.11304, 2.84384e-04, 1.76798e-04, -1.0289e-04, 9.12046e-06, -1.09219e-07, -2.19824e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
