"""US8395853B2/table-1: camera lens, 5 elements, 2.97 mm, f/1.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.97 / 1.62

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.191227, 1.0, (1.53, 55.8)),  # 1
    (1.022624, 3.059, None),
    (0.0, 0.079, None),  # 3: stop
    (50.0, 1.453, (1.53, 55.8)),
    (-4.020389, 0.07, None),  # 5
    (4.1, 2.91, (1.729, 54.7)),
    (-4.1, 0.01, None),
    (-4.096, 0.4, (1.847, 23.8)),
    (6.206, 0.1, None),
    (2.851068, 1.923, (1.53, 55.8)),  # 10
    (100.0, 0.7, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.516, 64.1)),
    (0.0, 0.242, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.66629, 1.84367e-02, -3.23783e-03, 1.64538e-04, -7.07044e-06, 0.0),
    2: (-2.14994, 1.73918e-01, -6.0181e-02, 2.44082e-02, -4.62617e-03, 1.00001e-04),
    4: (0.0, 5.89333e-03, 6.48984e-04, 4.43808e-04, -1.07624e-04, 0.0),
    5: (-7.18296, -1.33251e-02, 1.53938e-03, 1.35143e-04, -1.01274e-06, 0.0),
    10: (-6.70657, 2.36343e-02, -5.2059e-03, 6.16796e-04, -6.83968e-05, 0.0),
    11: (-1.0, 2.48644e-02, 4.4227e-03, -1.52526e-03, 1.02329e-04, 0.0),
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
