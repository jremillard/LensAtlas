"""US8724238B2/embodiment-8: miniature camera lens, 5 elements, 3.1 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.1 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.07, None),  # 1: stop
    (1.304, 0.548, (1.544, 55.9)),
    (58.823, 0.083, None),
    (-5.901, 0.323, (1.65, 21.4)),
    (-70.771, 0.279, None),  # 5
    (-1.878, 0.571, (1.544, 55.9)),
    (-0.625, 0.169, None),
    (-0.594, 0.259, (1.64, 23.3)),
    (-0.957, 0.403, None),
    (-1.251, 0.315, (1.544, 55.9)),  # 10
    (-38.461, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19512, -8.7327e-03, 7.5179e-02, -4.1019e-01, 6.6304e-01, -6.1037e-01, -1.6699e+00, 0.0),
    3: (-1.0, -3.8184e-01, -8.3684e-02, -7.3408e-01, 1.3446e-01, 1.2908e+00, -1.2066e+00, 0.0),
    4: (-1.0, -5.5094e-01, 3.2405e-01, -1.5421e+00, 1.9993e+00, 4.0778e-01, -4.7902e-01, 0.0),
    5: (-20.0, -2.7895e-01, 3.3968e-01, -5.6724e-01, -3.0945e-01, 1.1102e+00, -9.8384e-01, 0.0),
    6: (2.2862, -3.2312e-01, 5.4658e-01, -5.4372e-01, -7.4487e-01, -1.2634e+00, 3.319e+00, -2.4223e+00),
    7: (-0.58999, 7.5461e-01, -2.3044e-01, 8.2978e-02, 2.6113e-01, -2.9219e-01, 1.4871e-01, 3.3194e-01),
    8: (-1.9706, 7.0742e-01, -9.608e-01, 8.2171e-01, -5.743e-01, 2.0314e-01, 1.5161e-01, -2.3015e-01),
    9: (-1.2762, 3.5227e-01, -2.696e-01, 1.9411e-01, 4.2681e-02, -8.4395e-02, -4.5579e-02, 3.6588e-02),
    10: (-1.4915, 4.3533e-03, 1.0374e-01, -1.002e-01, 4.5273e-02, 2.3989e-02, -3.0577e-02, 7.5336e-03),
    11: (-1.0, -8.4547e-03, 1.1471e-02, -2.8764e-02, 1.4342e-02, -1.7449e-03, -6.0518e-04, 1.4191e-04),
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
