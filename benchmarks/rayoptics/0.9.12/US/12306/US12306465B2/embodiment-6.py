"""US12306465B2/embodiment-6: miniature camera lens, 5 elements, 6.26 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.26 / 1.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.06, None),  # 1: stop
    (6.597, 1.907, (1.544, 56)),
    (-750.5494, 0.885, None),
    (-6.42, 1.0, (1.686, 18.4)),
    (19.8037, 0.734, None),  # 5
    (3.2426, 2.9, (1.749, 35.3)),
    (-6.4371, 0.179, None),
    (-4.1508, 1.0, (1.66, 20.4)),
    (-14.7125, 0.16, None),
    (2.512, 0.5, (1.669, 19.5)),  # 10
    (1.9242, 1.081, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.865, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.169253, -1.06754e-03, -4.36797e-04, 5.70612e-05, -7.85024e-06, 0.0, 0.0),
    3: (50.0, -1.32288e-03, -1.04006e-03, 3.19481e-05, 2.77702e-07, 0.0, 0.0),
    4: (2.71094, 1.86457e-03, -1.64227e-03, 1.62237e-04, -1.4987e-06, 0.0, 0.0),
    5: (-50.0, -9.57405e-03, -1.18487e-05, 5.56281e-05, -2.46946e-06, 0.0, 0.0),
    6: (-1.24186, -4.10814e-03, 4.71417e-04, -4.21615e-05, 8.73443e-07, 0.0, 0.0),
    7: (0.670711, 3.02751e-03, 7.23411e-05, -9.93011e-06, 1.94701e-07, 0.0, 0.0),
    8: (-2.23337, 5.40555e-03, 2.1383e-05, -6.36626e-06, 2.76617e-07, -1.47444e-08, 0.0),
    9: (-50.0, 1.58131e-02, -1.05172e-03, 1.19537e-04, -1.02063e-05, 2.24703e-08, 0.0),
    10: (-4.33346, 1.43772e-03, -2.19188e-03, 3.37608e-04, -5.61021e-05, 7.67677e-06, -4.20288e-07),
    11: (-2.82128, -6.73011e-03, 2.28703e-04, -1.29455e-04, 1.64825e-05, 3.53695e-07, -9.49997e-08),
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
