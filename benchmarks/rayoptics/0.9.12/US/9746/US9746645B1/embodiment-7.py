"""US9746645B1/embodiment-7: miniature camera lens, 6 elements, 6.784 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.784 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.01, None),  # 1: stop
    (9.656225234, 0.475, (1.545, 55.96)),
    (13.53100951, 0.0, None),
    (0.0, 0.203, None),
    (22.14992328, 1.201, (1.545, 55.96)),  # 5
    (-4.951127921, 0.1, None),
    (10.41079669, 0.494, (1.642, 22.46)),
    (4.174542195, 0.737, None),
    (11.85909599, 1.182, (1.545, 55.96)),
    (9.623066067, 0.704, None),  # 10
    (-9.607836797, 1.6, (1.545, 55.96)),
    (-1.972174838, 0.1, None),
    (4.941644881, 1.316, (1.584, 29.88)),
    (1.724333133, 1.355, None),
    (0.0, 0.5, (1.517, 64.13)),  # 15
    (0.0, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-47.67497, -1.205654e-03, -4.991279e-03, 2.587823e-03, -9.584951e-04, 2.082758e-04, -2.400825e-05, 1.202013e-06, 1.181645e-09),
    3: (0.0, -2.176181e-02, -1.552467e-03, 2.325533e-03, -9.804232e-04, 2.638642e-04, -4.120887e-05, 2.856742e-06, 0.0),
    5: (0.0, -1.543736e-02, -4.929412e-03, 4.496228e-03, -1.771065e-03, 4.217027e-04, -5.838048e-05, 3.502747e-06, 0.0),
    6: (0.0, 7.810373e-03, -7.692406e-03, 3.053873e-03, -8.123019e-04, 1.262713e-04, -1.06297e-05, 3.58418e-07, 0.0),
    7: (0.0, -1.101912e-03, -2.565976e-03, 1.034234e-03, -3.320625e-04, 5.81253e-05, -4.886865e-06, 1.571676e-07, 0.0),
    8: (-0.1434629, -1.580139e-02, 4.1773e-03, -1.213702e-03, 2.032102e-04, -1.98442e-05, 1.074114e-06, -2.520141e-08, 0.0),
    9: (0.0, -1.133483e-02, 1.343996e-03, -4.169603e-04, 1.238789e-04, -1.861365e-05, 1.339987e-06, -3.709268e-08, 0.0),
    10: (0.0, -8.33726e-03, 1.259292e-03, -3.780144e-04, 6.968561e-05, -8.334539e-06, 4.951674e-07, -1.085109e-08, 0.0),
    11: (-64.51209, -8.406998e-03, 3.651241e-03, -8.693153e-04, 1.310075e-04, -1.221276e-05, 5.781129e-07, -1.008507e-08, 0.0),
    12: (-1.652298, 1.087671e-02, -2.774985e-03, 3.45197e-04, -2.062412e-05, 9.275343e-07, -5.338105e-08, 1.833187e-09, 0.0),
    13: (-36.30342, 7.601202e-03, -2.638282e-03, 3.615988e-04, -3.110969e-05, 1.639827e-06, -4.771654e-08, 5.801795e-10, 0.0),
    14: (-4.416116, -2.223484e-03, -2.223763e-05, 7.146473e-06, -4.45425e-07, 1.385414e-08, -2.23747e-10, 1.437973e-12, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
