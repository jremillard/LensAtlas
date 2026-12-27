"""US10288845B2/embodiment-13: camera lens, 5 elements, 11.5 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.5 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.831, None),  # 1: stop
    (3.141, 2.257, (1.545, 56)),
    (124.053, 0.228, None),
    (-131.058, 0.335, (1.671, 19.3)),
    (6.517, 0.987, None),  # 5
    (-7.18, 0.45, (1.671, 19.3)),
    (60.501, 0.131, None),
    (3.586, 1.004, (1.671, 19.3)),
    (10.785, 0.882, None),
    (-6.967, 0.304, (1.544, 56)),  # 10
    (-46.512, 0.5, None),
    (0.0, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 2.999, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20465, -3.7153e-04, 1.641e-04, -1.1085e-04, 2.7014e-05, -4.1834e-06, 0.0, 0.0),
    3: (-99.0, -1.1738e-03, 4.2343e-03, -1.9994e-03, 2.4212e-04, -7.1362e-06, 0.0, 0.0),
    4: (99.0, 2.6179e-02, -1.3145e-02, 4.5348e-03, -6.9219e-04, 4.0785e-05, 0.0, 0.0),
    5: (-99.0, 8.3676e-02, -5.7829e-02, 2.564e-02, -6.1403e-03, 7.8269e-04, 0.0, 0.0),
    6: (10.736, 1.4383e-01, -1.4839e-01, 8.507e-02, -3.1839e-02, 7.2324e-03, -6.9795e-04, 0.0),
    7: (99.0, 1.7605e-01, -2.2593e-01, 1.5322e-01, -6.0942e-02, 1.3044e-02, -1.14e-03, 0.0),
    8: (2.4607, 1.7759e-02, -7.7333e-02, 7.1251e-02, -3.0705e-02, 6.5606e-03, -5.7494e-04, 0.0),
    9: (25.526, -4.4855e-02, 3.3506e-02, -2.0559e-02, 1.5927e-02, -6.8386e-03, 1.6941e-03, -1.9241e-04),
    10: (16.21, -1.022e-01, 4.2439e-02, -6.885e-03, -3.2846e-03, 3.7871e-03, -1.3151e-03, 1.6298e-04),
    11: (-99.0, -8.4882e-02, 4.5469e-02, -2.3982e-02, 1.1195e-02, -3.7954e-03, 7.5551e-04, -6.8348e-05),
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
