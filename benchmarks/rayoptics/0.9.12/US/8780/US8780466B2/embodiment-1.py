"""US8780466B2/embodiment-1: miniature camera lens, 5 elements, 2.25 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.25 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.124, None),  # 1: stop
    (1.372, 0.384, (1.544, 55.9)),
    (1.923, 0.123, None),
    (1.204, 0.2, (1.64, 23.3)),
    (0.941, 0.109, None),  # 5
    (1.969, 0.588, (1.544, 55.9)),
    (-1.258, 0.228, None),
    (-0.415, 0.25, (1.64, 23.3)),
    (-0.705, 0.036, None),
    (0.909, 0.632, (1.544, 55.9)),  # 10
    (1.041, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.53491, -3.0628e-02, 2.9527e-01, -1.8476e+00, 4.681e+00, -5.4952e+00, 8.5519e-02, 0.0),
    3: (-30.0, -1.3787e-01, -2.6469e-01, -2.8982e-01, -1.2064e+00, 6.1352e-01, -1.2268e-01, 0.0),
    4: (-10.391, -7.0989e-01, -2.3733e-01, 1.3079e+00, -6.2759e+00, 4.4486e+00, 7.8495e-02, 0.0),
    5: (-5.5835, -6.5512e-01, 3.2511e-01, -6.2376e-01, -5.5261e-01, 7.416e-01, -3.0236e-01, 0.0),
    6: (-21.354, -7.2741e-02, -4.2778e-01, -2.1413e-01, 7.5821e-01, -1.764e+00, 1.9706e+00, -1.818e+00),
    7: (-0.31963, -1.6475e-01, 5.3229e-02, -7.7508e-01, 4.0123e-01, 2.4886e+00, -2.5229e+00, 0.0),
    8: (-2.5791, -3.0664e-01, -5.711e-01, 1.3781e+00, -1.511e+00, 1.0429e+00, 2.2227e+00, -2.7471e+00),
    9: (-0.77446, 4.9501e-01, -5.5834e-01, 2.9618e-01, 3.3761e-01, -1.9702e-01, -2.9144e-01, 3.4863e-01),
    10: (-8.425, -2.5297e-01, 1.726e-02, -7.4009e-02, 3.4758e-02, 3.1877e-02, 3.3125e-02, -2.6133e-02),
    11: (-4.8793, -1.1951e-01, 2.0933e-02, -1.1167e-02, 1.0392e-02, -5.6153e-03, 1.2907e-03, 0.0),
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
