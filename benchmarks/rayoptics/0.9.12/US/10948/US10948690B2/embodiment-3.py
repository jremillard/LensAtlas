"""US10948690B2/embodiment-3: miniature camera lens, 5 elements, 6.51 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.51 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.57, None),  # 1: stop
    (1.681, 0.994, (1.545, 56.1)),
    (-2.564, 0.045, None),
    (-2.272, 0.448, (1.671, 19.3)),
    (-2.85, 0.053, None),  # 5
    (-5.495, 0.23, (1.544, 56)),
    (2.175, 0.216, None),
    (0.0, 0.134, None),
    (6.246, 0.23, (1.544, 56)),
    (3.521, 1.954, None),  # 10
    (-4.025, 0.625, (1.544, 56)),
    (-202.925, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.25997, -3.1946e-03, 1.0177e-02, -1.4079e-02, 8.0393e-03, -2.5438e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-13.029, 1.3026e-01, -1.854e-01, 2.0752e-01, -1.3561e-01, 4.4815e-02, -6.0923e-03, 0.0, 0.0, 0.0),
    4: (-2.9493, 2.402e-01, -3.0128e-01, 3.1981e-01, -1.7922e-01, 2.9081e-02, 1.4025e-02, -5.2102e-03, 0.0, 0.0),
    5: (2.47, 4.4609e-01, -8.0135e-01, 1.4103e+00, -1.4971e+00, 1.0433e+00, -4.7852e-01, 1.0141e-01, 0.0, 0.0),
    6: (9.1769, 3.8388e-01, -7.8543e-01, 1.4696e+00, -1.3422e+00, 5.9212e-01, -6.0633e-02, -2.2614e-02, 0.0, 0.0),
    7: (-15.021, 6.3216e-03, 1.0386e-01, -4.6635e-01, 1.2158e+00, -1.5197e+00, 8.9438e-01, -1.3962e-01, 0.0, 0.0),
    9: (-11.31, -2.7609e-01, 5.1427e-01, -2.1194e+00, 5.2778e+00, -7.587e+00, 5.6873e+00, -1.7476e+00, 0.0, 0.0),
    10: (3.402, -1.5432e-01, 4.3799e-01, -1.3613e+00, 2.888e+00, -3.4738e+00, 2.1951e+00, -5.6741e-01, 0.0, 0.0),
    11: (-0.74331, -1.2151e-01, 1.1527e-01, -9.1984e-02, 5.432e-02, -2.2232e-02, 6.1902e-03, -1.1102e-03, 1.1471e-04, -5.1569e-06),
    12: (-90.0, -1.53e-01, 5.4946e-02, 4.7362e-03, -2.1483e-02, 1.3568e-02, -4.5693e-03, 9.0021e-04, -9.8322e-05, 4.6372e-06),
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
