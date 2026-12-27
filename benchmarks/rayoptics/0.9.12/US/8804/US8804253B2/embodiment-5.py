"""US8804253B2/embodiment-5: miniature camera lens, 5 elements, 3.78 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.78 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.082, None),  # 1: stop
    (1.73786, 0.581, (1.535, 56.3)),
    (-6.9134, 0.12, None),
    (-3.9728, 0.27, (1.634, 23.8)),
    (8.6144, 0.225, None),  # 5
    (2.80626, 0.286, (1.634, 23.8)),
    (2.921, 0.509, None),
    (15.674, 0.637, (1.544, 55.9)),
    (-2.75392, 0.258, None),
    (3.6027, 0.606, (1.535, 56.3)),  # 10
    (1.17886, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.670197, -1.06725e-02, -4.16175e-02, -9.02852e-03, -1.05101e-02, -1.00772e-01, 0.0),
    3: (-1.0, -1.51114e-02, -1.2035e-01, -4.89283e-02, 8.78696e-02, -7.88191e-02, 0.0),
    4: (-2.68806, 1.72078e-01, -2.40402e-01, 1.36533e-01, -5.44906e-02, 6.3616e-02, 0.0),
    5: (-1.0, 1.08511e-01, -3.56692e-02, -6.14849e-02, 3.34638e-02, -1.171e-02, 0.0),
    6: (-2.31563, -2.35188e-01, 1.85714e-01, -2.1786e-01, 1.30123e-01, -6.08407e-02, 0.0),
    7: (-15.0, -1.31673e-01, 3.52299e-02, 2.1061e-02, -5.78635e-02, 1.818e-02, 1.9596e-02),
    8: (-1.0, 2.87588e-02, -1.38406e-02, -8.1229e-02, 1.0732e-01, -6.21122e-02, 1.30017e-02),
    9: (-10.0, -1.65145e-02, -1.86529e-03, 1.29634e-03, 6.45625e-03, -3.1967e-03, 2.65673e-04),
    10: (-1.0, -2.87781e-01, 4.99728e-02, 2.22967e-02, -6.09795e-03, 6.40792e-05, -3.20018e-05),
    11: (-3.87902, -1.49626e-01, 6.77456e-02, -2.33847e-02, 5.13285e-03, -6.44227e-04, 3.44618e-05),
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
