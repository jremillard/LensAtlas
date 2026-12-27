"""US9091801B2/embodiment-7: miniature camera lens, 5 elements, 3.69 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.69 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.315, None),  # 1: stop
    (1.406, 0.501, (1.544, 55.9)),
    (2.551, 0.044, None),
    (2.101, 0.221, (1.64, 23.3)),
    (2.224, 0.566, None),  # 5
    (-4.571, 0.383, (1.544, 55.9)),
    (-4.919, 0.388, None),
    (10.681, 0.371, (1.614, 25.6)),
    (22.835, 0.155, None),
    (1.898, 0.833, (1.544, 55.9)),  # 10
    (1.37, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.291, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.011808, -5.304e-03, 9.8291e-02, -2.3559e-01, 3.2649e-01, -2.0223e-01, 4.4892e-02, -4.0312e-03),
    3: (-30.0, -1.1239e-01, -1.1021e-01, 7.9431e-01, -1.3843e+00, 1.2269e+00, -4.8639e-01, 0.0),
    4: (-9.6348, -2.4428e-01, 4.8227e-02, 7.0174e-01, -1.178e+00, 9.5289e-01, -3.7004e-01, 0.0),
    5: (-1.8896, -5.1256e-02, 1.4105e-02, 3.1081e-01, -7.6925e-02, -3.1981e-01, 3.6031e-01, 0.0),
    6: (5.0, -1.4147e-01, -1.679e-01, -1.8729e-01, 2.081e+00, -5.0691e+00, 5.2685e+00, -1.9016e+00),
    7: (8.1482, -1.3621e-01, -6.372e-02, -5.5957e-01, 1.9223e+00, -2.661e+00, 1.744e+00, -4.2319e-01),
    8: (-30.0, 2.7709e-01, -5.7553e-01, 5.6228e-01, -3.9055e-01, 1.5815e-01, -3.0389e-02, 1.7753e-03),
    9: (-30.0, 1.3326e-01, -1.7561e-01, 9.0657e-02, -3.8147e-02, 1.2293e-02, -2.1619e-03, 1.4374e-04),
    10: (-2.5021, -3.3494e-01, 2.0193e-01, -7.2025e-02, 1.6717e-02, -2.4307e-03, 1.9969e-04, -7.0615e-06),
    11: (-4.2431, -1.4531e-01, 8.4294e-02, -3.84e-02, 1.1323e-02, -1.9636e-03, 1.7944e-04, -6.6223e-06),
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
