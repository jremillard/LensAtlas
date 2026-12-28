"""US8576498B2/table-4: miniature camera lens, 5 elements, 3.82 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.82 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.932066, 0.626, (1.53, 55.8)),  # 1
    (-17.003581, 0.085, None),
    (0.0, -0.015, None),  # 3: stop
    (3.714753, 0.421, (1.634, 23.8)),
    (1.563196, 0.24, None),  # 5
    (-11.121554, 0.872, (1.544, 55.9)),
    (-1.48501, 0.424, None),
    (-1.484687, 0.521, (1.614, 25.6)),
    (-2.098129, 0.209, None),
    (2.467793, 0.678, (1.535, 56.3)),  # 10
    (1.287251, 0.405, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.879814, 1.00962e-02, 1.89016e-02, -2.07038e-02, 4.04248e-02, -1.66532e-02, 0.0, 0.0),
    2: (15.1889, 2.56148e-02, 5.49516e-02, 8.76055e-03, -1.8261e-01, 1.36627e-01, 0.0, 0.0),
    4: (-4.26992, -1.26347e-01, 1.28281e-01, -2.10163e-01, 1.06085e-01, -7.78112e-02, 0.0, 0.0),
    5: (0.061709, -1.69485e-01, 9.13251e-02, -5.96734e-02, -8.38859e-02, 1.65806e-01, 0.0, 0.0),
    6: (-8.63667, -8.04247e-02, -2.48673e-01, 7.78747e-01, -1.75607e+00, 1.31398e+00, 0.0, 0.0),
    7: (-2.50005, -1.11832e-01, -6.83402e-02, 1.93789e-02, 1.02152e-02, -3.04254e-02, 0.0, 0.0),
    8: (-7.94553, -2.68504e-02, -5.95036e-02, 8.09953e-02, -1.93743e-02, -1.24281e-02, 5.78229e-03, 0.0),
    9: (-9.46981, -1.83884e-02, -3.35763e-02, 7.43222e-02, -4.56612e-02, 1.24099e-02, -1.069e-03, 0.0),
    10: (-15.3814, -2.18667e-01, 2.89255e-02, 1.60019e-02, -5.43808e-03, -2.5482e-03, -1.07278e-04, 4.3816e-05),
    11: (-5.43399, -1.0914e-01, 3.58957e-02, -8.47671e-03, 6.2723e-04, 5.61759e-05, -1.63681e-05, 6.91035e-07),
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
