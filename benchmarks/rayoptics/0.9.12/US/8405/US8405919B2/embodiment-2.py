"""US8405919B2/embodiment-2: miniature camera lens, 4 elements, 2.97 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.97 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.116, None),  # 1: stop
    (1.24283, 0.339, (1.544, 55.9)),
    (3.0731, 0.404, None),
    (4.2626, 0.234, (1.544, 55.9)),
    (2.40556, 0.394, None),  # 5
    (-2.56755, 0.574, (1.53, 55.8)),
    (-0.5223, 0.04, None),
    (1.8997, 0.241, (1.53, 55.8)),
    (0.44928, 0.7, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.441, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.464729, 2.4682e-02, -3.35304e-02, 1.57375e-01, -4.52684e-01, -8.64164e-02, 0.0),
    3: (-1.0, -5.11805e-02, -1.23657e-01, 3.70396e-02, -2.30579e-01, -7.48167e-01, 0.0),
    4: (-1.0, -4.18851e-01, -1.0669e-01, -2.38094e-01, -3.20555e-01, 6.41982e-01, 1.51967e-01),
    5: (-1.0, -2.47124e-01, -7.20515e-02, 5.74152e-02, -3.36773e-02, -1.2159e-01, 5.28413e-01),
    6: (-8.7539, 1.28767e-01, -9.46741e-02, 1.19782e-01, -2.12502e-01, 9.27289e-02, 0.0),
    7: (-4.76257, -1.6492e-01, 1.57713e-01, 7.06963e-02, -8.2683e-02, 1.16225e-02, 0.0),
    8: (-5.2193, -2.67574e-01, 1.10601e-01, -1.70623e-02, -1.17143e-03, 1.50185e-03, -3.83819e-04),
    9: (-5.22747, -1.72407e-01, 7.3646e-02, -2.64292e-02, 4.80165e-03, -3.15488e-04, -2.53003e-05),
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
