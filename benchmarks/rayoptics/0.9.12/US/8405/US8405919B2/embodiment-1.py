"""US8405919B2/embodiment-1: miniature camera lens, 4 elements, 3.04 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.04 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.125, None),  # 1: stop
    (1.23282, 0.335, (1.544, 55.9)),
    (2.26197, 0.445, None),
    (1.8295, 0.246, (1.544, 55.9)),
    (2.09213, 0.446, None),  # 5
    (-1.04245, 0.451, (1.544, 55.9)),
    (-0.68044, 0.05, None),
    (2.11656, 0.426, (1.544, 55.9)),
    (0.84564, 0.6, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.515, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.410746, 1.62539e-02, -4.47049e-02, 2.57125e-01, -8.40867e-01, 6.7493e-01, 0.0),
    3: (-1.83483, -2.30948e-02, -9.88364e-02, 9.0839e-02, -3.81565e-01, -1.66666e-01, 0.0),
    4: (-0.873801, -1.0482e-01, -2.48981e-01, -2.39736e-01, 1.07657e-01, 5.22231e-01, -1.90354e+00),
    5: (0.0211882, -5.89221e-03, -1.82667e-01, -6.99122e-02, 2.44723e-02, 7.92992e-02, 3.34232e-02),
    6: (-0.371259, 1.70192e-01, 1.15566e-01, 2.17515e-01, -1.78345e-01, 1.9492e-02, 0.0),
    7: (-3.08415, -2.0922e-01, 1.92173e-01, 1.12763e-01, -7.71113e-02, -3.94624e-03, -3.51978e-04),
    8: (-0.552846, -1.81619e-01, 7.68327e-02, -1.95478e-02, -9.07977e-04, 1.63783e-03, -8.04728e-06),
    9: (-7.02751, -1.03346e-01, 4.58082e-02, -2.06972e-02, 5.21553e-03, -6.30917e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
