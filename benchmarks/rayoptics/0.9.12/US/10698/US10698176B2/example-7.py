"""US10698176B2/example-7: wide-angle lens, 4 elements, 2.17 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 2.17 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.088, 0.4, (1.5348, 55.7)),  # 1
    (1.381, 0.827, None),
    (-7.284, 2.172, (1.5348, 55.7)),
    (-4.814, 0.088, None),  # 4: stop
    (0.0, 0.981, None),  # 5
    (1.775, 1.181, (1.5348, 55.7)),
    (-2.781, 0.05, None),
    (-5.925, 0.4, (1.6503, 21.5)),
    (22.508, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 1.895, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.25e-02, -8.56e-03, 1.764e-03, -1.525e-03),
    4: (5.674, -3.88e-02, 1.345e-02, 1.631e-02, -6.53e-02),
    6: (0.0, -4.063e-02, -2.792e-03, -1.631e-03, 1.357e-04),
    7: (1.369, -6.472e-02, 1.315e-02, 3.065e-03, 6.413e-04),
    8: (0.0, -1.063e-01, 2.527e-02, -6.042e-03, 3.765e-03),
    9: (0.0, -5.4e-03, 3.82e-03, -1.237e-03, 4.962e-04),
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
