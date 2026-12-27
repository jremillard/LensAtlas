"""US8891178B2/embodiment-3: miniature camera lens, 4 elements, 6.19 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.19 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (5.8076, 2.052, 1.524),  # 1
    (3.0779, 1.391, None),
    (0.0, 0.252, None),  # 3: stop
    (-2.58758, 1.49, 1.524),
    (-4.7129, 0.1, None),  # 5
    (2.37285, 2.5, (1.524, 2.67)),
    (-2.17497, 0.165, None),
    (-1.56632, 1.197, 1.593),
    (-4.4025, 2.0, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.5, None),
    (0.0, 0.55, 1.51),
    (0.0, 2.463, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.95546, 1.02174e-02, -3.01884e-04, 3.74596e-05, -2.77836e-06, 0.0, 0.0),
    2: (-10.0, 7.63173e-02, -1.21387e-02, 6.85397e-03, -1.00465e-03, 0.0, 0.0),
    4: (-1.04599, 4.88759e-02, -2.79226e-02, 2.18581e-02, -2.15092e-02, 1.22684e-02, -2.95526e-03),
    5: (-10.0, -1.92121e-02, -4.16144e-03, 2.04234e-03, -1.0659e-03, 2.67127e-04, -3.0959e-05),
    6: (-1.4478, -1.7159e-02, 3.20644e-03, -6.8181e-04, 3.41723e-05, 0.0, 0.0),
    7: (-2.46197, 2.34147e-03, 1.87373e-03, -6.24308e-04, 4.95997e-05, 0.0, 0.0),
    8: (-1.82791, 2.70212e-02, -3.11978e-03, 1.89407e-04, -2.10725e-06, 0.0, 0.0),
    9: (-9.23184, 1.70206e-02, 6.5623e-04, -4.13177e-04, 2.38842e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 4: 8}  # number: front surface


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
        sm.add_surface(
            [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
        )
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
