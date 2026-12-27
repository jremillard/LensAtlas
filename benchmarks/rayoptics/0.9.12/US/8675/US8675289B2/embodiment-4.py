"""US8675289B2/embodiment-4: miniature camera lens, 5 elements, 2.77 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.77 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.173, None),  # 1: stop
    (1.33578, 0.443, (1.544, 55.9)),
    (3.5775, 0.178, None),
    (3.3513, 0.24, (1.65, 21.4)),
    (1.99703, 0.128, None),  # 5
    (-19.3798, 0.427, (1.544, 55.9)),
    (-1.22169, 0.296, None),
    (-0.58216, 0.24, (1.65, 21.4)),
    (-0.79422, 0.12, None),
    (1.72377, 0.778, (1.544, 55.9)),  # 10
    (1.16204, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.144376, -7.51255e-03, 1.25625e-01, -4.63802e-01, 9.75174e-01, -1.10184e+00, 8.55184e-02, 0.0),
    3: (5.91588, -1.8307e-01, 5.22366e-03, -1.25585e-01, -4.22194e-01, 2.45857e-02, -1.22676e-01, 0.0),
    4: (-4.77168, -5.60681e-01, 4.04828e-01, -1.53669e+00, 1.26396e+00, -4.66058e-02, 7.84948e-02, 0.0),
    5: (-7.61112, -3.22446e-01, 2.7594e-01, -4.4566e-01, 1.24513e-01, -3.73841e-02, 1.5283e-02, 0.0),
    6: (-1.0, -1.60129e-01, -1.33515e-02, 5.97104e-01, -2.72228e-01, -1.70491e+00, 2.94968e+00, -1.818e+00),
    7: (0.562445, 3.71743e-02, -5.65742e-02, 1.35128e-01, 7.7578e-01, -5.24138e-01, -2.83862e-05, 0.0),
    8: (-2.55532, 7.31245e-02, -7.43673e-01, 1.40888e+00, -1.2317e+00, 2.11793e-01, 4.02431e-01, -4.23905e-01),
    9: (-0.719354, 4.13822e-01, -3.6169e-01, 1.10034e-01, 2.14659e-01, -1.13449e-01, -1.43991e-01, 1.21197e-01),
    10: (-20.5612, -2.43761e-01, 9.78274e-02, -4.8365e-02, 1.2488e-02, 5.67496e-03, -4.56969e-04, -6.50514e-04),
    11: (-7.08121, -9.2946e-02, 4.16771e-02, -1.94221e-02, 5.59743e-03, -1.03565e-03, 9.88464e-05, 0.0),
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
