"""US8089698B1/embodiment-3: wide-angle lens, 4 elements, 0.72 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.72 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.4076, 1.558, (1.53, 55.8)),  # 1
    (0.68132, 1.41, None),
    (1.79211, 2.5, (1.634, 23.8)),
    (8.8106, 0.244, None),
    (0.0, 0.05, None),  # 5: stop
    (4.7773, 0.949, (1.514, 56.8)),
    (-5.017, 0.094, None),
    (2.51873, 1.195, (1.514, 56.8)),
    (-1.08842, 0.403, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (5.14427, -9.56895e-04, 1.32728e-05, 8.29229e-08, -2.97322e-09),
    2: (-0.912973, -2.68009e-02, -7.08899e-03, 1.42594e-03, -6.8868e-04),
    3: (-0.564934, 1.10884e-02, -3.9404e-03, 1.76285e-03, -1.99072e-04),
    4: (4.95827, 8.12012e-02, -1.27056e-02, -2.00209e-02, 5.8933e-02),
    6: (2.6803, -1.43396e-02, -3.05178e-02, -1.63667e-02, 8.72273e-02),
    7: (7.3219, -1.41009e-01, -2.08103e-01, 2.32367e-01, -9.82784e-02),
    8: (-1.0, -1.72883e-01, 3.53527e-02, -7.07624e-02, 5.57994e-03),
    9: (-0.59529, 1.96085e-01, -4.44116e-03, -4.65379e-02, 1.39106e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
