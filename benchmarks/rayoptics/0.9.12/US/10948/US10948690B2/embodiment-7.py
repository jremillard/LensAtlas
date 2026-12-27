"""US10948690B2/embodiment-7: miniature camera lens, 5 elements, 7.64 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.64 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.411, None),  # 1: stop
    (1.881, 0.927, (1.534, 55.9)),
    (-2.208, 0.055, None),
    (-1.811, 1.076, (1.582, 30.2)),
    (-4.498, 0.043, None),  # 5
    (-14.504, 0.325, (1.544, 56)),
    (2.393, 0.092, None),
    (0.0, 0.173, None),
    (2.416, 0.2, (1.544, 56)),
    (2.434, 1.725, None),  # 10
    (-2.476, 1.499, (1.582, 30.2)),
    (-3.734, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.26703, -1.8397e-03, 8.9577e-03, -2.917e-02, 3.8796e-02, -3.1809e-02, 1.3124e-02, -2.4234e-03, 0.0, 0.0),
    3: (-8.2051, 1.2524e-01, -2.3512e-01, 3.0711e-01, -2.8076e-01, 1.6807e-01, -5.7763e-02, 8.2464e-03, 0.0, 0.0),
    4: (-1.979, 2.5127e-01, -3.8323e-01, 4.9791e-01, -4.5835e-01, 2.7903e-01, -9.6939e-02, 1.4227e-02, 0.0, 0.0),
    5: (0.29909, 4.7469e-01, -1.3402e+00, 3.6125e+00, -6.2619e+00, 6.7662e+00, -3.9887e+00, 9.5442e-01, 0.0, 0.0),
    6: (27.437, 2.9098e-01, -1.0749e+00, 3.5393e+00, -6.7277e+00, 7.7131e+00, -4.7814e+00, 1.231e+00, 0.0, 0.0),
    7: (-37.909, -6.2142e-02, -1.6845e-01, 1.1291e+00, -2.9455e+00, 3.8953e+00, -2.714e+00, 8.2262e-01, 0.0, 0.0),
    9: (-47.936, -1.8819e-01, -8.1138e-01, 2.6547e+00, -4.8899e+00, 4.888e+00, -2.4724e+00, 5.0028e-01, 0.0, 0.0),
    10: (-41.452, -2.0788e-02, -6.662e-01, 2.0391e+00, -3.4746e+00, 3.5787e+00, -1.9703e+00, 4.4506e-01, 0.0, 0.0),
    11: (-5.7475, -8.0997e-02, 6.9136e-02, -8.7642e-02, 9.6219e-02, -7.1315e-02, 3.4939e-02, -1.0757e-02, 1.8797e-03, -1.4229e-04),
    12: (-0.59619, -6.1145e-02, 4.7068e-02, -3.4494e-02, 1.9086e-02, -7.2901e-03, 1.8568e-03, -2.9975e-04, 2.7714e-05, -1.1152e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
