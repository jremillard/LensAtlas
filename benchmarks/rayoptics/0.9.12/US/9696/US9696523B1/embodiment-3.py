"""US9696523B1/embodiment-3: miniature camera lens, 5 elements, 2.894 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.894 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1
    (0.0, -0.1, None),  # 2: stop
    (1.597, 0.634, (1.544, 56)),
    (-3.077, 0.026, None),
    (7.474, 0.24, (1.651, 21.5)),  # 5
    (1.559, 0.297, None),
    (3.889, 0.246, (1.651, 21.5)),
    (4.304, 0.175, None),
    (-2.362, 0.676, (1.544, 56)),
    (-0.674, 0.142, None),  # 10
    (-72.042, 0.404, (1.535, 56)),
    (0.775, 0.284, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.471, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-12.558, 3.3034e-01, -7.346e-01, 1.1805e+00, -1.6647e+00, 1.0684e+00, -2.6268e-01),
    4: (-18.142, 4.2063e-02, -1.6975e-01, -1.4745e+00, 5.0018e+00, -6.5507e+00, 3.1525e+00),
    5: (73.94, 1.2696e-02, 3.2336e-01, -2.2612e+00, 5.3587e+00, -5.325e+00, 1.8725e+00),
    6: (-6.3484, -1.09e-03, 7.3576e-01, -2.0928e+00, 3.3401e+00, -2.3613e+00, 6.4374e-01),
    7: (-75.202, -7.697e-02, -1.1819e+00, 4.2373e+00, -7.9795e+00, 7.7685e+00, -2.8429e+00),
    8: (0.25509, -4.034e-02, -9.5486e-01, 2.2527e+00, -2.9951e+00, 2.418e+00, -8.2645e-01),
    9: (3.3679, 2.5517e-01, -1.4262e-01, -1.285e+00, 3.1516e+00, -2.5396e+00, 6.8703e-01),
    10: (-4.8114, -4.9189e-01, 1.4053e+00, -2.6957e+00, 2.8666e+00, -1.4614e+00, 2.8086e-01),
    11: (-223.55, -4.041e-02, -1.9189e-01, 2.1541e-01, -9.124e-02, 1.7874e-02, -1.35e-03),
    12: (-6.5621, -1.3418e-01, 6.9369e-02, -3.175e-02, 9.107e-03, -1.41e-03, 1.42e-06),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
