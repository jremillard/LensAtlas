"""US8456758B1/embodiment-6: miniature camera lens, 5 elements, 3.53 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.53 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.72885, 0.495, (1.53, 55.8)),  # 1
    (-121.1184, 0.0, None),
    (0.0, 0.256, None),  # 3: stop
    (-3.5385, 0.304, (1.65, 21.4)),
    (-23.8095, 0.336, None),  # 5
    (-4.3306, 0.296, (1.53, 55.8)),
    (-2.15086, 0.37, None),
    (-1.74342, 0.577, (1.544, 55.9)),
    (-1.17809, 0.131, None),
    (2.10375, 0.669, (1.544, 55.9)),  # 10
    (0.88284, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.337, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.14787, 2.41666e-02, -7.6123e-02, 1.86955e-01, -3.16234e-01, 0.0, 0.0, 0.0),
    2: (-90.0, -4.80522e-02, -1.60052e-01, 1.47319e-01, -2.54435e-01, 0.0, 0.0, 0.0),
    4: (-26.1638, -1.26742e-01, 1.33457e-02, -1.06051e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, -9.86815e-03, 3.98519e-02, -4.79704e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-2.3186, -1.01332e-01, 2.43875e-02, 7.96562e-02, -1.42463e-02, 0.0, 0.0, 0.0),
    7: (-1.0221, -1.66005e-02, -2.37179e-02, 1.92866e-02, 4.69984e-02, 0.0, 0.0, 0.0),
    8: (0.180595, 2.33234e-01, -1.70606e-01, 1.16136e-01, -5.28968e-02, 1.14457e-02, 0.0, 0.0),
    9: (-1.55862, 7.19218e-02, -5.09643e-03, 4.59311e-03, -1.04609e-02, 7.84549e-03, -2.66431e-03, 3.12531e-04),
    10: (-16.9503, -1.23481e-01, 5.9921e-02, -1.35426e-02, 1.67049e-03, -1.00866e-04, 1.59975e-06, 0.0),
    11: (-4.40788, -6.44247e-02, 2.36153e-02, -5.15596e-03, 6.31833e-04, -3.7622e-05, 7.75331e-07, 0.0),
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
