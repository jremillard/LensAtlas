"""US9435983B2/embodiment-1: miniature camera lens, 6 elements, 3.43 mm, f/1.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.43 / 1.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.379, None),  # 1: stop
    (1.971, 0.608, (1.544, 55.9)),
    (20.123, 0.072, None),
    (2.175, 0.22, (1.639, 23.5)),
    (1.453, 0.33, None),  # 5
    (5.257, 0.605, (1.544, 55.9)),
    (-6.297, 0.235, None),
    (-1.849, 0.369, (1.639, 23.5)),
    (-3.921, 0.035, None),
    (2.764, 0.767, (1.544, 55.9)),  # 10
    (11.071, 0.084, None),
    (1.38, 0.515, (1.544, 55.9)),
    (1.038, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.211, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14122, 6.0019e-03, -2.0455e-02, 5.2521e-02, -6.5019e-02, 4.4922e-02, -1.2911e-02, 0.0),
    3: (56.571, -1.399e-01, 3.8146e-01, -5.0071e-01, 3.7508e-01, -1.555e-01, 2.6323e-02, 0.0),
    4: (-20.854, -1.5961e-01, 3.9683e-01, -5.2655e-01, 3.7709e-01, -1.5573e-01, 2.934e-02, 0.0),
    5: (-10.711, 1.0006e-01, -2.3491e-01, 4.8993e-01, -5.7385e-01, 3.2447e-01, -6.7935e-02, 0.0),
    6: (-27.135, -2.1102e-02, -2.0765e-02, 2.484e-02, -5.0577e-02, 3.1913e-02, -3.2508e-03, 0.0),
    7: (19.46, -1.0022e-01, 1.0466e-01, -1.1443e-01, -1.1064e-01, 3.1028e-01, -2.0637e-01, 4.4824e-02),
    8: (0.059832, -4.2234e-02, 2.5525e-01, -4.1883e-01, 4.0121e-01, -1.7178e-01, 2.4733e-02, 0.0),
    9: (-1.6319, -1.7273e-01, 2.7202e-01, -2.9855e-01, 2.1903e-01, -8.0629e-02, 1.1357e-02, 0.0),
    10: (-4.1407, -6.2428e-02, 4.2657e-02, -7.7588e-02, 5.0411e-02, -1.8616e-02, 2.9934e-03, 0.0),
    11: (-84.42, 6.6726e-03, 7.6962e-03, -2.6784e-02, 1.1361e-02, -1.7195e-03, 8.0226e-05, 0.0),
    12: (-1.991, -3.8651e-01, 1.8957e-01, -5.8319e-02, 1.3599e-02, -2.2647e-03, 2.304e-04, -1.0791e-05),
    13: (-2.024, -2.7404e-01, 1.6911e-01, -7.5249e-02, 2.2681e-02, -4.1865e-03, 4.1525e-04, -1.6809e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
