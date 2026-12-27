"""US10310221B2/embodiment-6: wide-angle lens, 4 elements, 1.39 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.39 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-26.46, 0.55, (1.537, 55.9)),  # 1
    (1.875, 0.922, None),
    (0.0, 0.1, None),  # 3: stop
    (1.765, 0.817, (1.537, 55.9)),
    (-1.395, 0.357, None),  # 5
    (-1.046, 0.471, (1.527, 55.7)),
    (-1.045, 0.074, None),
    (1.195, 0.42, (1.619, 23.3)),
    (1.181, 0.3, None),
    (0.0, 0.7, (1.51, 64.2)),  # 10
    (0.0, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-72.668, 2.1975e-01, -2.4431e-01, 1.8195e-01, -1.0751e-01, 3.6727e-02, -5.0906e-03),
    2: (-44.156, 9.8144e-01, -2.3159e+00, 4.2399e+00, -6.018e+00, 4.8819e+00, -1.6126e+00),
    4: (-33.839, 5.3492e-01, -2.9867e+00, 9.3755e+00, -1.9186e+01, 1.6183e+01, 3.234e+00),
    5: (0.54861, 1.8092e-01, -4.8245e-01, -1.3473e-02, 1.5793e-01, 1.7362e-02, 7.4138e-02),
    6: (-0.85087, 9.1549e-01, -1.6999e+00, 3.0342e+00, -5.0798e+00, 5.3801e+00, -2.2292e+00),
    7: (-0.62538, 1.5426e-01, -1.9343e-02, 1.1771e+00, -2.8298e+00, 2.9997e+00, -1.1349e+00),
    8: (-4.4639, -2.4577e-01, -1.2083e-01, 1.0507e-01, -2.1117e-01, 3.2619e-01, -1.3536e-01),
    9: (-0.616, -2.0505e-01, -1.3377e-01, 2.0359e-01, -1.2457e-01, 3.787e-02, -4.9277e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
