"""US10571661B2/embodiment-9: miniature camera lens, 8 elements, 3.86 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.86 / 1.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.151, 0.28, (1.545, 56)),  # 1
    (3.716, 0.036, None),
    (5.716, 0.479, (1.545, 56)),
    (-79.92, -0.091, None),
    (0.0, 0.131, None),  # 5: stop
    (2.789, 0.23, (1.671, 19.5)),
    (1.963, 0.239, None),
    (3.469, 0.416, (1.544, 56)),
    (9.24, 0.008, None),
    (0.0, 0.294, None),  # 10
    (289.494, 0.3, (1.671, 19.5)),
    (10.084, 0.131, None),
    (-4.209, 0.412, (1.544, 56)),
    (-1.436, 0.025, None),
    (3.218, 0.311, (1.671, 19.5)),  # 15
    (2.28, 0.468, None),
    (1.955, 0.3, (1.544, 56)),
    (1.089, 0.4, None),
    (0.0, 0.21, (1.544, 56)),
    (0.0, 0.464, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.89343, 3.895e-04, -6.2198e-02, 7.4568e-02, -6.845e-02, 2.7613e-02, -3.8984e-03, 0.0, 0.0, 0.0),
    2: (-2.3345, 1.0493e-01, -3.2556e-01, 2.9849e-01, -1.2902e-01, 2.2641e-02, 0.0, 0.0, 0.0, 0.0),
    3: (4.5756, 1.2733e-01, -3.302e-01, 3.0684e-01, -1.3107e-01, 2.2766e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -7.9076e-02, 7.5898e-02, -6.2072e-02, 2.5707e-02, -4.0658e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-40.185, -1.0115e-02, -1.0082e-01, 2.2283e-01, -2.097e-01, 1.0351e-01, -2.191e-02, 0.0, 0.0, 0.0),
    7: (-12.107, 1.609e-02, -6.9715e-02, 8.9668e-02, -4.8533e-02, 4.0565e-03, 4.2449e-03, 0.0, 0.0, 0.0),
    8: (-8.4956, 1.0368e-02, -5.3904e-02, 7.2664e-02, -9.311e-02, 4.7107e-02, -5.3997e-03, 0.0, 0.0, 0.0),
    9: (20.174, -2.6874e-02, -3.8909e-02, 3.5918e-02, -3.308e-02, -9.8007e-03, 1.0043e-02, 0.0, 0.0, 0.0),
    11: (42.796, -1.9191e-01, 2.2513e-01, -6.726e-01, 1.0847e+00, -8.8028e-01, 3.2943e-01, -4.2575e-02, 0.0, 0.0),
    12: (50.02, -3.4442e-01, 9.4401e-01, -2.0258e+00, 2.2812e+00, -1.3709e+00, 4.1296e-01, -4.8647e-02, 0.0, 0.0),
    13: (9.0278, -3.0802e-01, 1.6535e+00, -3.2859e+00, 3.3697e+00, -1.9098e+00, 5.6896e-01, -7.0189e-02, 0.0, 0.0),
    14: (-1.2769, 1.8294e-01, -1.5725e-01, 1.0542e-01, -1.0842e-01, 7.3005e-02, -2.1593e-02, 2.1925e-03, 0.0, 0.0),
    15: (-0.56433, 2.3101e-01, -6.2576e-01, 7.3086e-01, -5.936e-01, 3.2195e-01, -1.133e-01, 2.3354e-02, -2.0933e-03, 0.0),
    16: (-8.3566, 8.2653e-02, -2.0036e-01, 1.4729e-01, -7.0438e-02, 2.0545e-02, -3.1913e-03, 2.0176e-04, 0.0, 0.0),
    17: (-6.058, -4.8461e-01, 4.4529e-01, -4.7691e-01, 3.9168e-01, -1.9931e-01, 6.2121e-02, -1.1651e-02, 1.21e-03, -5.3445e-05),
    18: (-5.265, -2.4576e-01, 1.6291e-01, -9.645e-02, 4.3144e-02, -1.2142e-02, 1.9595e-03, -1.5725e-04, 3.2002e-06, 1.8901e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
