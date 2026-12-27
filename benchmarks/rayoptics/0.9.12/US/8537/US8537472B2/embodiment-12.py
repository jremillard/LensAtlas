"""US8537472B2/embodiment-12: miniature camera lens, 5 elements, 3.88 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.88 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.65008, 0.4, (1.544, 55.9)),  # 1
    (-22.2222, -0.004, None),
    (0.0, 0.667, None),  # 3: stop
    (-19.305, 0.26, (1.64, 23.3)),
    (5.011, 0.15, None),  # 5
    (-20.0, 0.269, (1.64, 23.3)),
    (-9.4431, 0.15, None),
    (-13.7019, 1.14, (1.544, 55.9)),
    (-0.80076, 0.214, None),
    (-66.6667, 0.3, (1.544, 55.9)),  # 10
    (0.83367, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.575809, -3.8629e-02, 2.49839e-02, -2.74567e-01, 5.89494e-01, -7.30697e-01, 3.2687e-01),
    2: (-1.0, -5.98181e-02, 1.24559e-01, -1.1138e+00, 3.53848e+00, -5.55477e+00, 3.3556e+00),
    4: (-1.0, -2.20433e-01, 2.96919e-02, -5.72422e-02, 5.41614e-02, -2.54531e-01, 2.39603e-01),
    5: (-1.0, -1.97835e-01, -3.23899e-02, -3.95239e-02, -1.58817e-02, 4.29394e-02, -6.0102e-03),
    6: (-20.0, 1.14002e-02, -5.7408e-02, -5.94963e-02, 4.54997e-02, 3.25239e-02, -2.52444e-02),
    7: (-19.4907, 3.21781e-02, 2.03967e-02, -9.98589e-03, 2.89254e-03, -5.71422e-03, 1.74513e-03),
    8: (-1.0, 1.21598e-02, 2.88603e-02, -2.30374e-02, 1.42312e-02, -5.17292e-03, 8.17459e-04),
    9: (-3.85911, -7.26893e-02, 3.53462e-02, -1.6337e-02, 6.03977e-03, 4.89769e-04, -2.25337e-04),
    10: (-1.0, -3.68484e-02, -6.09985e-02, 3.66928e-02, -8.34201e-03, 2.11031e-04, 7.64864e-05),
    11: (-5.82545, -7.53556e-02, 1.52077e-02, -2.58292e-03, 2.26288e-04, -2.93619e-05, 2.61728e-06),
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
