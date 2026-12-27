"""US9557535B1/embodiment-3: miniature camera lens, 5 elements, 2.76 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.76 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.537, 0.24, (1.544, 55.9)),  # 1
    (-11.005, 0.098, None),
    (0.0, -0.046, None),  # 3: stop
    (2.419, 0.451, (1.544, 55.9)),
    (4.386, 0.278, None),  # 5
    (-17.632, 0.301, (1.639, 23.5)),
    (3.025, 0.086, None),
    (6.083, 1.089, (1.544, 55.9)),
    (-0.821, 0.282, None),
    (44.829, 0.355, (1.544, 55.9)),  # 10
    (0.826, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (6.1862, -3.0154e-02, 2.1252e-01, 2.4079e-01, -1.3773e+00, 2.1388e+00, -1.1471e+00, 0.0),
    2: (-83.984, 1.7649e-01, 4.8686e-01, -1.2494e+00, 1.8173e+00, -8.7316e-01, 0.0, 0.0),
    4: (-22.419, 3.3718e-01, 1.2687e-01, -1.5094e+00, 3.0783e+00, -2.445e+00, 0.0, 0.0),
    5: (-2.1326, -2.9827e-01, 1.9651e-01, -1.0484e+00, 1.4575e+00, -1.037e+00, 0.0, 0.0),
    6: (-12.459, -6.8439e-01, 5.6813e-01, -1.9559e+00, 2.863e+00, -1.0905e+00, 5.1145e-02, 0.0),
    7: (-67.666, -1.8669e-01, -1.7278e-01, 7.0708e-01, -7.7236e-01, 3.6501e-01, 0.0, 0.0),
    8: (26.595, -5.8747e-02, 2.106e-01, -7.5742e-01, 1.9033e+00, -2.5682e+00, 1.7195e+00, -4.6052e-01),
    9: (-4.5051, -3.3126e-01, 6.2861e-01, -8.2805e-01, 7.4788e-01, -3.2147e-01, 4.9417e-02, 1.7758e-03),
    10: (-34.022, -2.3558e-01, 4.0838e-02, 8.5739e-02, -1.0045e-01, 5.8485e-02, -1.6547e-02, 3.1531e-06),
    11: (-4.8889, -1.7051e-01, 1.0901e-01, -5.149e-02, 1.4614e-02, -2.2402e-03, 1.2787e-04, 0.0),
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
