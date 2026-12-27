"""US8422146B1/embodiment-4: miniature camera lens, 4 elements, 2.81 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.81 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.41887, 0.399, (1.544, 55.9)),  # 1
    (26.512, 0.035, None),
    (0.0, 0.301, None),  # 3: stop
    (-5.3501, 0.23, (1.607, 26.6)),
    (9.5238, 0.2, None),  # 5
    (-2.53098, 0.896, (1.534, 55.1)),
    (-0.61367, 0.099, None),
    (-40.8163, 0.415, (1.534, 55.1)),
    (0.77953, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.433, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-11.5591, 4.8508e-01, -9.93869e-01, 1.82099e+00, -2.91118e+00, 2.03504e+00, -1.32674e+00),
    2: (0.00000000000234394, -4.06348e-02, -2.85251e-01, 6.89055e-02, 2.35979e+00, -2.01508e+01, 3.80088e+01),
    4: (0.0000000000000067424, -1.34833e-01, 3.55726e-01, -8.75937e+00, 4.10638e+01, -1.00158e+02, 9.98312e+01),
    5: (-30.0, 1.96603e-01, -6.2139e-01, 2.11604e+00, -7.54443e+00, 1.36027e+01, -9.19609e+00),
    6: (7.67658, 1.42341e-01, 5.42665e-01, -1.62682e+00, 5.05435e+00, -7.72734e+00, 4.53823e+00),
    7: (-3.80986, -4.96734e-01, 1.00693e+00, -1.46397e+00, 1.30892e+00, -2.99454e-01, -9.2404e-02),
    8: (-30.0, -1.13259e-01, 2.15181e-02, 4.19367e-02, -2.50837e-02, 5.65376e-03, -5.5116e-04),
    9: (-7.4724, -1.54606e-01, 8.81597e-02, -4.07696e-02, 1.01077e-02, -1.04382e-03, -1.23202e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
