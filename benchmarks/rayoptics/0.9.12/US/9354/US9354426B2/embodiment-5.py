"""US9354426B2/embodiment-5: miniature camera lens, 6 elements, 3.24 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.24 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.112, None),  # 1: stop
    (2.233, 0.387, (1.535, 56.3)),
    (7.446, 0.06, None),
    (2.651, 0.256, (1.633, 23.4)),
    (2.835, 0.224, None),  # 5
    (-28.571, 0.686, (1.535, 56.3)),
    (-2.108, 0.18, None),
    (-0.823, 0.345, (1.633, 23.4)),
    (-1.57, 0.053, None),
    (6.091, 0.921, (1.535, 56.3)),  # 10
    (-0.859, 0.067, None),
    (6.823, 0.387, (1.535, 56.3)),
    (0.71, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.444, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.2134, 4.2222e-03, 4.3401e-01, -1.5917e+00, 1.706e+00, 2.0282e+00, -3.6199e+00),
    3: (-16.024, -1.9156e-01, 1.9053e-01, 6.5246e-01, -1.5698e+00, 6.6955e-01, -3.4243e-01),
    4: (-20.0, -2.9127e-01, 5.7747e-01, -1.0863e+00, 1.1754e+00, 1.4439e-02, -1.9141e+00),
    5: (-2.8509, -2.7784e-01, 2.2287e-01, -1.9672e-01, 1.0448e-01, -2.7001e-01, 1.111e-01),
    6: (-1.0, -1.3537e-01, -3.855e-02, 1.2037e-01, -1.5649e-01, -1.1287e-01, 1.2615e-01),
    7: (0.46261, -4.59e-02, -1.6872e-01, 5.7257e-02, 1.5621e-02, -2.1144e-03, -7.7322e-03),
    8: (-1.3111, 3.2307e-01, -8.9506e-01, 1.132e+00, -9.2436e-01, 5.9454e-01, -1.9054e-01),
    9: (-1.9309, 1.3518e-01, -2.7409e-01, 3.245e-01, -2.4822e-01, 1.289e-01, -2.8163e-02),
    10: (-19.773, -1.7326e-01, 1.4917e-01, -9.7622e-02, 1.4582e-02, 2.3164e-03, 7.8494e-04),
    11: (-4.7709, -5.8048e-02, -3.4956e-02, 1.041e-01, -8.3531e-02, 2.6542e-02, -2.7389e-03),
    12: (-1.0, -1.3872e-01, 3.9401e-02, -7.2971e-03, 6.5865e-04, 1.722e-04, -3.1458e-05),
    13: (-4.6524, -7.5707e-02, 2.4043e-02, -6.1049e-03, 1.0253e-03, -1.0923e-04, 5.5298e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
