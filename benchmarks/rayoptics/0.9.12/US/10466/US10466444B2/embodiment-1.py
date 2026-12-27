"""US10466444B2/embodiment-1: miniature camera lens, 6 elements, 6.36 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.36 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.064, 1.235, (1.545, 56.1)),  # 1
    (-7.465, 0.06, None),
    (-30.55, 0.22, (1.584, 28.2)),
    (4.829, 0.06, None),
    (4.561, 0.447, (1.544, 56)),  # 5
    (4.722, 0.085, None),
    (0.0, 0.152, None),  # 7: stop
    (6.554, 0.614, (1.614, 26)),
    (2.287, 1.067, None),
    (-17.955, 0.308, (1.544, 56)),  # 10
    (0.0, 0.064, None),
    (-100.0, 0.561, (1.681, 18.6)),
    (-20.846, 0.3, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.909, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.10409, -2.7106e-03, -5.3834e-04, 4.8224e-04, -9.6809e-05, -6.349e-05, 0.0, 0.0),
    2: (-60.723, -1.1871e-01, 3.0883e-01, -2.4013e-01, 8.1255e-02, -1.0084e-02, 0.0, 0.0),
    3: (-18.424, -2.3143e-01, 5.3156e-01, -4.0857e-01, 1.3651e-01, -1.5699e-02, 0.0, 0.0),
    4: (0.75269, -4.4389e-02, -2.7032e-02, 3.7249e-01, -3.779e-01, 1.1231e-01, 0.0, 0.0),
    5: (12.693, 1.1556e-01, -2.5899e-01, 4.6339e-01, -3.1265e-01, 6.421e-02, 0.0, 0.0),
    6: (-99.0, 2.9863e-02, -5.4703e-02, 1.5282e-02, 7.7034e-02, -6.2498e-02, 0.0, 0.0),
    8: (42.997, -2.1555e-01, 1.4332e-01, -6.2372e-02, -1.5647e-01, 2.9304e-01, -1.7693e-01, 0.0),
    9: (3.4318, -1.2324e-01, 1.0875e-01, -2.5967e-02, -1.0241e-01, 1.8598e-01, -9.3295e-02, 0.0),
    10: (-90.284, -9.5941e-02, -1.1158e-01, -3.5643e-02, 3.4539e-01, -4.6441e-01, 2.6214e-01, -5.2662e-02),
    11: (0.0, 3.6536e-01, -1.1663e+00, 1.3808e+00, -8.983e-01, 3.1516e-01, -5.3286e-02, 3.1257e-03),
    12: (90.0, 3.3023e-01, -8.4278e-01, 9.728e-01, -6.2756e-01, 2.2898e-01, -4.4208e-02, 3.5189e-03),
    13: (-56.39, -8.1561e-03, -5.953e-02, 5.5036e-02, -2.1988e-02, 3.0287e-03, 1.914e-04, -5.6412e-05),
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
