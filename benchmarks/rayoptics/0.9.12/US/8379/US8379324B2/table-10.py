"""US8379324B2/table-10: miniature camera lens, 5 elements, 4.57 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.57 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.55814, 0.757, (1.544, 55.9)),  # 1
    (-25.7304, 0.046, None),
    (0.0, 0.04, None),  # 3: stop
    (-22.1597, 0.26, (1.634, 23.8)),
    (3.2914, 0.458, None),  # 5
    (-5.4294, 0.315, (1.634, 23.8)),
    (-8.8797, 0.444, None),
    (-6.8276, 0.824, (1.544, 55.9)),
    (-1.15036, 0.506, None),
    (-1.13339, 0.35, (1.535, 56.3)),  # 10
    (-18.5874, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.278, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.582989, 2.19235e-02, 2.66709e-02, -3.95824e-02, 5.72844e-02, -3.52738e-02, 8.60352e-03, 0.0),
    2: (-1.0, 4.59412e-02, -3.39737e-02, 4.62463e-02, -4.28087e-02, 2.03949e-03, 1.36219e-02, 0.0),
    4: (373.983, 4.77999e-02, -2.09552e-02, -3.56539e-04, 8.18099e-02, -1.40835e-01, 8.41915e-02, 0.0),
    5: (-1.0, 1.25562e-02, -3.54047e-03, 3.68894e-02, -6.7963e-02, 5.35561e-02, 7.93322e-09, 0.0),
    6: (-60.1011, -2.78959e-01, 5.08314e-02, -1.68151e-01, 2.03302e-02, 8.46118e-02, 7.90905e-09, 0.0),
    7: (-1.0, -1.91839e-01, 6.55814e-02, -9.40251e-02, 6.95807e-02, -1.09319e-02, 1.17069e-02, 0.0),
    8: (-2.08437, -1.01153e-01, 4.43497e-02, 9.2335e-03, -1.39739e-02, 7.149e-03, -2.14174e-03, 0.0),
    9: (-0.817755, 5.76715e-02, -2.03799e-02, 3.56954e-02, -1.23582e-02, 8.56881e-04, 2.75189e-05, 0.0),
    10: (-1.8698, 1.13165e-01, -4.25816e-02, 7.50418e-03, -6.76709e-04, 5.55063e-05, -3.13819e-06, 5.63188e-08),
    11: (-1.0, 1.98571e-02, -1.43392e-02, 2.03738e-03, 5.61727e-06, -2.96278e-05, -2.40407e-06, 8.24025e-07),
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
