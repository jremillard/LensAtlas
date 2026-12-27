"""US9277152B2/embodiment-5: miniature camera lens, 6 elements, 3.06 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.06 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.092, 0.324, (1.535, 55.7)),  # 1
    (3.629, 0.058, None),
    (1.775, 0.278, (1.544, 55.9)),
    (5.286, 0.05, None),
    (0.0, 0.161, None),  # 5: stop
    (4.439, 0.274, (1.64, 23.3)),
    (2.33, 0.241, None),
    (-10.338, 0.642, (1.544, 55.9)),
    (-1.759, 0.237, None),
    (1.506, 0.24, (1.53, 55.8)),  # 10
    (1.332, 0.607, None),
    (1.155, 0.288, (1.535, 55.7)),
    (0.866, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.206, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.0812, -2.1732e-02, 1.2337e-01, -3.2001e-01, 3.826e-01, -1.6036e-01, 0.0, 0.0),
    2: (3.0, -3.7909e-01, 8.5777e-01, -1.5472e+00, 1.9119e+00, -9.1023e-01, 0.0, 0.0),
    3: (0.73731, -4.2918e-01, 7.0156e-01, -1.4128e+00, 1.8718e+00, -2.2008e-01, -9.9085e-01, 0.0),
    4: (47.993, -2.8157e-01, -1.0829e-01, 1.1262e-01, -2.4241e-01, 2.4406e+00, -4.1227e+00, 0.0),
    6: (-9.8418, -3.3351e-01, -4.1209e-02, 1.0656e-01, 1.8418e-01, 2.5876e-01, 4.4405e-01, 0.0),
    7: (-6.816, -1.1754e-01, -2.5794e-02, 9.5758e-02, -6.3277e-02, 1.6227e-01, -1.5331e-01, 0.0),
    8: (-10.0, 8.7992e-02, -7.2116e-02, 3.8815e-01, -7.1702e-01, 6.0552e-01, -2.0736e-01, 0.0),
    9: (-10.0, -2.4087e-01, 2.4791e-01, -1.5424e-01, 1.4101e-01, -3.8354e-02, -9.7818e-03, 0.0),
    10: (-4.5172, -1.2843e-02, -1.9117e-01, 1.394e-01, -4.5867e-02, 5.8148e-03, -1.0825e-03, 0.0),
    11: (-4.6096, 9.3295e-02, -3.203e-01, 3.0384e-01, -1.7106e-01, 5.9422e-02, -1.2003e-02, 1.0726e-03),
    12: (-2.5463, -2.1855e-01, 3.4027e-02, 1.9658e-02, -1.0475e-02, 2.1743e-03, -2.1449e-04, 8.1231e-06),
    13: (-2.1516, -2.079e-01, 1.0433e-01, -4.3826e-02, 1.2966e-02, -2.3838e-03, 2.4273e-04, -1.039e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
