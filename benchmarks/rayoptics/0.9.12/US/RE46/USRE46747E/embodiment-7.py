"""USRE46747E/embodiment-7: miniature camera lens, 5 elements, 2.8 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.8 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.11989, 0.426, (1.544, 55.9)),  # 1
    (-5.8212, -0.023, None),
    (0.0, 0.052, None),  # 3: stop
    (-26.0898, 0.23, (1.607, 28.6)),
    (1.84281, 0.202, None),  # 5
    (4.1445, 0.263, (1.544, 55.9)),
    (12.3081, 0.308, None),
    (-1.25558, 0.281, (1.607, 26.6)),
    (-1.6974, 0.03, None),
    (1.20578, 0.63, (1.535, 56.3)),  # 10
    (1.03595, 0.4, None),
    (0.0, 0.15, (1.516, 64.1)),
    (0.0, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.489422, -4.78999e-02, 6.66855e-02, -1.21705e+00, 1.43194e+00, -2.11137e+00, 6.59418e-01, 0.0),
    2: (-1.0, -2.5494e-01, 1.32984e+00, -3.89996e+00, 3.47957e+00, -4.24481e-01, -1.61826e-01, 0.0),
    4: (0.0, -1.94436e-01, 2.6646e+00, -6.65036e+00, 7.47017e+00, -4.21842e-01, 2.70839e-01, -3.70015e+00),
    5: (1.47669, -1.12985e-01, 1.58624e+00, -2.91786e+00, 3.51316e+00, -1.72993e-01, 1.9208e-01, 0.0),
    6: (-3.17412, -3.85344e-01, 8.02814e-02, 1.13524e+00, -7.14912e-01, -3.03682e+00, 5.86777e+00, 0.0),
    7: (-1.0, -1.73728e-01, -5.35306e-01, 1.10409e+00, -3.78156e-02, -4.14795e-02, -6.63675e-01, 7.54633e-02),
    8: (-20.0369, 2.59742e-01, -1.44905e+00, 1.65899e+00, -1.00404e+00, 3.05325e-01, -1.76754e-01, 0.0),
    9: (-0.333565, 3.01686e-01, -5.22751e-01, 1.1212e-01, 3.82854e-01, -8.90255e-02, -3.15349e-01, 1.67192e-01),
    10: (-16.2425, -3.62768e-01, 1.90515e-01, -5.2952e-02, 9.38154e-03, 4.86369e-03, -3.22899e-03, 5.03307e-04),
    11: (-7.88149, -1.64726e-01, 8.05776e-02, -3.72522e-02, 1.00866e-02, -2.07221e-03, 2.57944e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
