"""US8922909B2/embodiment-1: miniature camera lens, 5 elements, 3.74 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.74 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.175, None),  # 1: stop
    (2.032, 0.47, (1.544, 55.9)),
    (-263.946, 0.03, None),
    (2.181, 0.25, (1.65, 21.4)),
    (1.412, 0.284, None),  # 5
    (124.009, 0.551, (1.544, 55.9)),
    (-2.808, 0.498, None),
    (-0.63, 0.32, (1.64, 23.3)),
    (-1.049, 0.03, None),
    (1.268, 1.02, (1.535, 55.7)),  # 10
    (2.031, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.646, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0714, -8.4108e-03, -1.5168e-03, 1.8056e-03, -8.8081e-02, 2.0966e-01, -2.2964e-01, 7.1422e-02),
    3: (5.0, 3.1583e-02, 2.9537e-02, -6.1921e-02, -1.8644e-01, 2.7117e-01, -2.164e-01, 7.6083e-02),
    4: (-15.565, 5.0526e-02, -3.0609e-02, -7.9384e-02, -2.6755e-02, -5.7592e-02, 1.9413e-02, 1.5743e-02),
    5: (-6.2105, 5.8404e-02, -1.5144e-02, -4.2118e-01, 1.5195e+00, -2.9598e+00, 2.6977e+00, -9.1379e-01),
    6: (5.0, -6.3337e-02, -4.9594e-03, 5.3428e-03, -8.6243e-03, -3.6756e-02, 3.0051e-01, -1.9391e-01),
    7: (3.9473, 5.3711e-03, -1.5353e-01, 4.353e-01, -6.7201e-01, 6.3073e-01, -2.2943e-01, 2.8931e-02),
    8: (-3.8979, -2.5165e-01, 2.6756e-01, -4.2684e-02, -3.9255e-02, 1.1619e-02, 2.4649e-02, -1.619e-02),
    9: (-0.76363, 1.0144e-01, 4.4522e-03, 3.3889e-02, -1.9174e-03, -4.8088e-03, -1.6018e-03, 7.6164e-04),
    10: (-13.482, -9.9728e-02, 5.1553e-02, -3.0815e-02, 1.0557e-02, -1.5922e-03, 7.938e-05, 3.2837e-07),
    11: (-11.042, -4.8309e-02, 1.2017e-02, -3.926e-03, 5.7301e-04, 4.2376e-06, -1.1853e-05, 9.7578e-07),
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
