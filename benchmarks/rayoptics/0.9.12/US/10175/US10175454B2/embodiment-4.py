"""US10175454B2/embodiment-4: miniature camera lens, 6 elements, 2.11 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.11 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.021, 2.815, (1.729, 54.7)),  # 1
    (4.381, 5.964, None),
    (-4.474, 2.904, (1.566, 37.4)),
    (-3.806, 1.456, None),
    (4.359, 2.815, (1.511, 56.8)),  # 5
    (-3.888, -0.089, None),
    (0.0, 0.285, None),  # 7: stop
    (-34.563, 0.43, (1.661, 20.3)),
    (2.786, 0.085, None),
    (3.925, 1.386, (1.511, 56.8)),  # 10
    (-2.668, 1.154, None),
    (26.621, 0.491, (1.614, 26)),
    (2.664, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.498, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-4.4583, -1.5388e-03, 2.2886e-05, -3.668e-06, 2.4732e-07, -4.1331e-09, 0.0, 0.0),
    4: (-5.0619, -1.4551e-03, -4.0641e-06, 3.1475e-06, -1.4714e-07, 3.442e-09, 0.0, 0.0),
    5: (-0.79945, 9.6207e-03, -1.5569e-03, 1.1199e-04, 2.9978e-05, -6.2244e-06, 0.0, 0.0),
    6: (-43.488, -1.836e-02, 1.8602e-02, -1.8294e-02, 8.6517e-03, -1.5595e-03, 0.0, 0.0),
    8: (9.8683, 1.5303e-02, -4.203e-02, 1.8445e-02, -4.3918e-03, 0.0, 0.0, 0.0),
    9: (-1.8592, -5.6959e-02, 4.3501e-02, -2.7523e-02, 8.6529e-03, -1.1886e-03, 0.0, 0.0),
    10: (2.8872, -5.8571e-02, 4.9905e-02, -2.3928e-02, 5.1285e-03, -1.3415e-04, -8.0462e-05, 0.0),
    11: (-3.2699, -3.4425e-02, 5.3039e-03, 3.4213e-03, -3.3502e-03, 1.4499e-03, -1.8268e-04, 0.0),
    12: (99.0, -1.643e-01, 5.2239e-02, -1.383e-02, 2.9545e-03, -4.2198e-04, 2.2556e-05, 1.375e-06),
    13: (-11.065, -9.2171e-02, 3.4832e-02, -1.09e-02, 2.3816e-03, -3.3525e-04, 2.6773e-05, -9.0855e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
