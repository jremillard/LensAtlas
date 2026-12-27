"""US8456757B2/table-16: miniature camera lens, 5 elements, 4.4 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.4 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.68337, 0.645, (1.544, 55.9)),  # 1
    (-11.9928, 0.035, None),
    (0.0, 0.065, None),  # 3: stop
    (13.6986, 0.28, (1.634, 23.8)),
    (1.76598, 0.184, None),  # 5
    (2.57468, 0.471, (1.633, 23.4)),
    (3.2809, 0.582, None),
    (-7.4189, 0.849, (1.544, 55.9)),
    (-1.07803, 0.377, None),
    (-1.11382, 0.35, (1.544, 55.9)),  # 10
    (-24.2542, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.795363, 1.2113e-02, 8.29191e-03, -3.1694e-02, 3.64252e-02, -2.39299e-02, 0.0),
    2: (-1.0, 7.95628e-02, -1.15102e-01, 1.1438e-01, -1.20757e-01, 4.95671e-02, 0.0),
    4: (-90.0, 7.71133e-02, -5.75647e-02, 8.17528e-02, -1.23138e-01, 6.82891e-02, 0.0),
    5: (-9.31008, 1.49572e-01, -7.80682e-02, 1.15666e-01, -6.28572e-02, 1.02689e-02, 0.0),
    6: (-22.6453, 5.8473e-02, -1.37701e-01, 1.34107e-01, -3.99191e-02, 0.0, 0.0),
    7: (-15.7082, 1.75525e-02, -1.63691e-02, -1.87046e-02, 2.78991e-02, -5.12225e-04, -4.12593e-03),
    8: (1.59757, -8.74946e-02, 3.39475e-02, 1.11678e-02, -1.43375e-02, 7.31358e-04, 1.33508e-03),
    9: (-0.839115, 8.17336e-02, -3.34545e-02, 3.65165e-02, -9.55402e-03, -1.93053e-04, 1.42641e-04),
    10: (-2.12771, 1.0624e-01, -3.40381e-02, 6.78338e-03, -7.34436e-04, 2.51859e-05, 1.36232e-06),
    11: (-1.0, 1.71818e-02, -1.46079e-02, 3.00054e-03, -2.70471e-04, -1.42339e-05, 3.75991e-06),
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
