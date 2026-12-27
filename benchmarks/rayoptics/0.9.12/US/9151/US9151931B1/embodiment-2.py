"""US9151931B1/embodiment-2: miniature camera lens, 5 elements, 4.09 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.09 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.238, None),  # 1: stop
    (1.536, 0.472, (1.535, 55.7)),
    (-45.582, 0.091, None),
    (5.418, 0.272, (1.65, 21.5)),
    (1.937, 0.494, None),  # 5
    (-5.845, 0.735, (1.535, 55.7)),
    (-7.229, 0.389, None),
    (2.038, 0.533, (1.544, 55.9)),
    (64.661, 0.58, None),
    (-2.049, 0.407, (1.535, 55.7)),  # 10
    (5.909, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.253, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.24219, -4.0584e-03, 9.794e-03, -2.3033e-02, -4.5527e-03, 3.0554e-02, 6.5113e-03, -7.2153e-02),
    3: (16.053, -1.0599e-03, 3.8731e-02, -1.8513e-02, -9.7901e-02, 2.0572e-02, 1.0823e-01, -1.2996e-01),
    4: (-89.366, 3.9092e-03, 6.3289e-02, -4.8515e-02, -6.4478e-02, -3.2852e-03, 9.4606e-02, -6.5448e-02),
    5: (-1.1003, -2.7519e-02, 1.4389e-01, -4.224e-02, -6.0694e-02, 6.195e-02, 9.8043e-02, -8.642e-02),
    6: (31.43, -1.7439e-01, 3.2816e-01, -7.6088e-01, 7.9413e-01, 1.6416e-03, -7.0345e-01, 4.5073e-01),
    7: (24.024, -3.1772e-01, 3.384e-01, -4.834e-01, 5.3936e-01, -4.09e-01, 1.7717e-01, -3.2387e-02),
    8: (-9.4973, -6.0256e-02, -6.5562e-03, -1.0137e-02, 2.2765e-03, -5.1953e-05, -2.2317e-04, 6.3609e-05),
    9: (-68.733, 3.0439e-02, -2.9661e-02, 4.5977e-03, 5.7859e-05, 1.4487e-05, 1.2982e-06, -2.1135e-06),
    10: (-0.35517, -3.929e-02, 5.5357e-02, -2.2844e-02, 6.9548e-03, -1.3206e-03, 1.3445e-04, -5.4425e-06),
    11: (3.4082, -9.8569e-02, 4.1557e-02, -1.6635e-02, 3.8184e-03, -4.4048e-04, 2.0145e-05, 1.7044e-07),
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
