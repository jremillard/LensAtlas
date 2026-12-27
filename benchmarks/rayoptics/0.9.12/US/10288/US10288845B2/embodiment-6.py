"""US10288845B2/embodiment-6: camera lens, 5 elements, 11.99 mm, f/2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.99 / 2.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.962, None),  # 1: stop
    (3.012, 2.113, (1.545, 56)),
    (-8.961, 0.05, None),
    (-7.745, 0.35, (1.639, 23.3)),
    (5.941, 0.559, None),  # 5
    (-7.105, 0.35, (1.614, 26)),
    (-100.0, 0.05, None),
    (6.913, 0.645, (1.671, 19.3)),
    (-65.172, 2.845, None),
    (-16.994, 0.35, (1.544, 56)),  # 10
    (12.292, 0.404, None),
    (0.0, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 2.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.091621, 3.3553e-04, 2.5711e-05, -1.1095e-05, -2.4628e-06, 1.4412e-07, 0.0, 0.0),
    3: (-22.512, 9.293e-03, -5.8522e-03, 2.544e-03, -5.6052e-04, 4.8371e-05, 0.0, 0.0),
    4: (6.2189, 2.1456e-02, -8.2987e-03, 4.1818e-03, -1.0208e-03, 9.3338e-05, 0.0, 0.0),
    5: (-73.235, 6.4106e-02, -3.5309e-02, 1.7395e-02, -4.383e-03, 4.3447e-04, 0.0, 0.0),
    6: (13.443, 1.2634e-01, -1.1371e-01, 6.1413e-02, -2.1637e-02, 4.493e-03, -3.8668e-04, 0.0),
    7: (-62.824, 1.5977e-01, -1.8641e-01, 1.2317e-01, -4.9907e-02, 1.1154e-02, -1.0313e-03, 0.0),
    8: (10.998, 1.1771e-02, -6.2227e-02, 5.6618e-02, -2.5519e-02, 5.7889e-03, -5.4531e-04, 0.0),
    9: (17.735, -3.5405e-02, 2.1613e-02, -1.3125e-02, 7.2243e-03, -2.4791e-03, 4.1723e-04, -2.7238e-05),
    10: (64.461, -1.0323e-01, 2.6523e-02, -2.2775e-03, -6.47e-03, 4.6314e-03, -1.3596e-03, 1.5016e-04),
    11: (15.093, -1.0091e-01, 3.7037e-02, -1.438e-02, 3.8297e-03, -5.0751e-04, -3.008e-06, 5.6791e-06),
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
