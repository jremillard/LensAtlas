"""US8675289B2/embodiment-11: miniature camera lens, 5 elements, 2.69 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.69 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.084, None),  # 1: stop
    (1.49175, 0.534, (1.53, 55.8)),
    (-45.7322, 0.269, None),
    (-5.5258, 0.22, (1.632, 23.4)),
    (3.1957, 0.051, None),  # 5
    (5.6216, 0.546, (1.53, 55.8)),
    (-0.98878, 0.272, None),
    (-0.674, 0.31, (1.614, 25.6)),
    (-0.80486, 0.053, None),
    (-22.9885, 0.795, (1.53, 55.8)),  # 10
    (1.49145, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.178, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36106, -4.43661e-02, 4.27146e-02, -1.21829e-01, 8.26566e-02, -1.10184e+00, 8.55185e-02, 0.0),
    3: (20.0, -1.15179e-01, -3.26615e-01, 6.27819e-01, -1.16115e+00, -3.28612e-02, -1.22676e-01, 0.0),
    4: (4.89019, -6.15468e-01, 9.01991e-01, -1.07892e+00, 1.59134e-01, -1.0465e-01, 7.84949e-02, 0.0),
    5: (-37.785, -3.3327e-01, 4.28779e-01, -4.2524e-01, -6.1036e-03, -6.54936e-02, 4.88201e-02, 0.0),
    6: (20.0, -6.9144e-02, -2.32924e-01, 4.81925e-01, -2.33129e-01, -1.68997e+00, 2.96101e+00, -1.7716e+00),
    7: (-0.115418, 1.61626e-01, -3.55035e-03, 7.39e-03, 6.567e-01, -4.95949e-01, -8.97857e-03, 0.0),
    8: (-0.817305, 4.1509e-02, -2.36569e-01, 1.24919e+00, -1.34638e+00, 5.04166e-01, 3.95601e-01, -4.21114e-01),
    9: (-0.537748, 5.65227e-02, 7.11105e-02, 8.04424e-02, 9.27795e-02, -6.4795e-02, -4.45212e-02, 5.20915e-02),
    10: (-20.0, -2.39529e-01, 1.0374e-01, -4.96521e-02, 1.21381e-02, 5.31833e-03, -4.75049e-04, -6.22991e-04),
    11: (-5.37873, -9.54901e-02, 4.41261e-02, -2.07573e-02, 5.93182e-03, -9.41511e-04, 6.12254e-05, 0.0),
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
