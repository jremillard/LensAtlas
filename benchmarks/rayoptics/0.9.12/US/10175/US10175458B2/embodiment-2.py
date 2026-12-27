"""US10175458B2/embodiment-2: miniature camera lens, 5 elements, 9.15 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 9.15 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.0, (1.559, 40.4)),  # 1
    (0.0, 0.2, None),
    (2.47, 1.375, (1.545, 56)),
    (-16.381, 0.096, None),
    (0.0, 0.122, None),  # 5: stop
    (-3.784, 0.35, (1.639, 23.3)),
    (5.31, 0.045, None),
    (1.987, 0.51, (1.66, 20.4)),
    (3.329, 0.164, None),
    (169.384, 0.5, (1.671, 19.5)),  # 10
    (-6409.622, 0.24, None),
    (9.972, 0.5, (1.584, 28.2)),
    (3.901, 0.4, None),
    (0.0, 5.0, (1.559, 40.4)),
    (0.0, 0.35, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.23007, -6.3911e-03, 6.1418e-03, -4.8805e-03, 1.6399e-03, -2.2872e-04, 0.0),
    4: (-12.832, 2.9921e-02, 5.5882e-02, -1.0639e-01, 7.4521e-02, -2.4436e-02, 3.0842e-03),
    6: (-1.8587, 2.1187e-01, -1.5308e-01, 3.4717e-02, 1.9417e-02, -1.3341e-02, 2.2774e-03),
    7: (-0.49766, 8.1243e-02, -9.735e-02, 2.2222e-02, 9.9607e-03, -3.7761e-03, 6.1958e-04),
    8: (-0.67275, -1.3478e-01, 5.0827e-02, 1.7035e-03, -3.2226e-02, 2.6761e-02, -5.766e-03),
    9: (4.8902, -2.7609e-02, -3.1918e-02, 1.2981e-01, -1.5861e-01, 8.5551e-02, -1.6072e-02),
    10: (-90.0, 1.3054e-01, -5.016e-02, 6.8676e-02, -1.0117e-01, 6.181e-02, -1.3613e-02),
    11: (-90.0, 1.1649e-01, 4.2535e-02, -1.2998e-01, 1.09e-01, -4.4954e-02, 6.8919e-03),
    12: (-16.271, -4.8428e-02, 8.5686e-02, -1.5516e-01, 1.3863e-01, -5.9815e-02, 1.026e-02),
    13: (-19.802, -3.2406e-02, 2.7881e-02, -4.7107e-02, 3.9528e-02, -1.6127e-02, 2.5976e-03),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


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
