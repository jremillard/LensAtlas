"""US10156702B2/embodiment-2: miniature camera lens, 6 elements, 4.32 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.32 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.427, None),  # 1: stop
    (1.702, 0.593, (1.545, 56)),
    (11.304, 0.085, None),
    (7.85, 0.23, (1.66, 20.4)),
    (1.876, 0.128, None),  # 5
    (2.414, 0.594, (1.584, 28.2)),
    (-88.14, 0.483, None),
    (-97.91, 0.32, (1.639, 23.5)),
    (100.0, 0.301, None),
    (-82.409, 0.511, (1.639, 23.5)),  # 10
    (17.091, 0.173, None),
    (2.623, 0.595, (1.544, 55.9)),
    (1.492, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.419, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.74127, 1.5624e-02, 3.5172e-03, 7.3769e-03, -1.8053e-02, 1.2405e-02, -4.3991e-03, 0.0),
    3: (16.771, 2.8209e-02, 2.5805e-02, -1.2805e-01, 1.1089e-01, -3.5881e-02, 2.1226e-03, 0.0),
    4: (13.882, -5.696e-02, 1.4272e-01, -3.141e-01, 3.2406e-01, -1.5227e-01, 2.6767e-02, 0.0),
    5: (-2.3125, -7.2785e-02, 2.0129e-01, -3.6523e-01, 4.2242e-01, -2.4223e-01, 5.4284e-02, 0.0),
    6: (2.8181, -7.2224e-02, 1.0689e-01, -2.356e-01, 2.4796e-01, -1.3032e-01, 1.4399e-02, 5.1923e-03),
    7: (90.0, -1.3998e-04, -1.4465e-01, 4.4135e-01, -7.9713e-01, 7.8649e-01, -4.1353e-01, 8.9332e-02),
    8: (-1.0, -3.3927e-02, -3.3277e-01, 8.3931e-01, -1.3248e+00, 1.1644e+00, -5.4586e-01, 1.0427e-01),
    9: (-1.0, 4.2102e-03, -2.8905e-01, 4.2125e-01, -3.6771e-01, 1.7113e-01, -3.0149e-02, 3.019e-03),
    10: (-50.0, 1.2628e-01, -3.3977e-01, 3.2586e-01, -2.5523e-01, 1.2156e-01, -2.9659e-02, 1.4415e-05),
    11: (19.315, 4.3489e-02, -6.5011e-02, 2.1682e-02, -4.4136e-03, 1.0843e-03, -2.0505e-04, -2.5412e-05),
    12: (-5.3177, -3.1354e-01, 2.196e-01, -1.0348e-01, 3.2347e-02, -6.0745e-03, 6.1251e-04, 0.0),
    13: (-6.3501, -1.4896e-01, 8.6436e-02, -3.9818e-02, 1.1737e-02, -2.0368e-03, 1.8637e-04, -6.8268e-06),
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
