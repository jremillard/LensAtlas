"""US9128266B2/embodiment-6: miniature camera lens, 5 elements, 2.87 mm, f/2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.87 / 2.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.092, None),  # 1: stop
    (1.201, 0.2, (1.544, 55.9)),
    (1.025, 0.086, None),
    (1.699, 0.483, (1.544, 55.9)),
    (-1.524, 0.03, None),  # 5
    (-20.487, 0.322, (1.64, 23.3)),
    (2.276, 0.449, None),
    (-1.081, 0.469, (1.544, 55.9)),
    (-1.307, 0.03, None),
    (1.354, 0.759, (1.535, 55.7)),  # 10
    (1.145, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.167, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.083, 2.4356e-02, -1.9231e-01, -1.1101e+00, 1.8998e+00, -2.0658e+00, 0.0, 0.0),
    3: (-3.1534, 1.0301e-02, -2.1414e-01, -1.0913e+00, 6.4606e-01, -5.8373e-01, 0.0, 0.0),
    4: (-9.9473, 1.4152e-01, -2.0542e-02, -8.4305e-01, 9.8372e-01, 4.8181e-01, -8.9488e-01, 0.0),
    5: (-5.8764, -1.021e-01, -1.7556e+00, 1.4002e+01, -5.4451e+01, 1.1212e+02, -1.1296e+02, 4.3603e+01),
    6: (1.0, -1.8494e-01, 9.322e-02, 2.2743e-01, -1.4717e+00, 2.098e+00, -1.5004e+00, 1.9616e-11),
    7: (-7.0093, -1.1706e-01, 1.4856e-01, -5.1237e-01, 9.8099e-01, -7.8351e-01, 1.9554e-01, 2.4874e-10),
    8: (-11.625, -2.9105e-01, -9.441e-01, 5.9032e+00, -1.7268e+01, 2.9474e+01, -2.497e+01, 8.0482e+00),
    9: (-1.2147, -1.2575e-01, -8.2834e-01, 3.6159e+00, -7.2782e+00, 8.5682e+00, -5.0974e+00, 1.1659e+00),
    10: (-10.184, -3.0937e-01, 8.0404e-02, 1.9724e-01, -2.4653e-01, 1.345e-01, -3.8603e-02, 4.5253e-03),
    11: (-5.359, -9.2889e-02, -3.2109e-02, 6.4139e-02, -4.0264e-02, 1.2846e-02, -2.0893e-03, 1.3046e-04),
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
