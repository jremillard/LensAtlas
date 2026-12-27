"""US11307385B2/embodiment-3: wide-angle lens, 4 elements, 0.76 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.76 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-0.861, 0.4, (1.545, 56.1)),  # 1
    (-4.024, 0.888, None),
    (0.0, 0.042, None),  # 3: stop
    (2.756, 0.512, (1.534, 55.9)),
    (-14.891, 0.093, None),  # 5
    (0.684, 0.582, (1.544, 56)),
    (-0.468, -0.255, None),
    (0.0, 0.285, None),
    (-0.946, 0.275, (1.669, 19.4)),
    (1.078, 0.43, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.089, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-13.382, 6.4734e-01, -8.6487e-01, 8.9342e-01, -6.2461e-01, 2.9387e-01, -8.2745e-02, 9.9807e-03),
    2: (-90.0, 2.903e+00, -1.4981e+01, 9.5457e+01, -3.8296e+02, 8.7757e+02, -1.0199e+03, 4.6031e+02),
    4: (1.1104, -8.3525e-01, -1.1049e+01, 1.1488e+02, -1.056e+03, 2.2512e+03, -3.9908e+02, 0.0),
    5: (-90.0, -4.7061e+00, 1.5881e+01, -8.957e+01, 3.3402e+02, -5.0812e+02, -6.5446e+02, 1.8061e+03),
    6: (-9.0335, -3.5618e-01, -1.2671e+00, -4.5008e+01, 2.2326e+02, -3.1903e+02, 1.086e+02, 0.0),
    7: (-7.8214, 1.3982e+00, -3.4245e+01, 1.7688e+02, -4.0401e+02, 3.8043e+02, -7.0554e+01, 0.0),
    9: (-2.4426, 4.4298e+00, -8.3641e+01, 5.2582e+02, -1.5389e+03, 1.9956e+03, -4.3171e+02, -9.4231e+02),
    10: (-16.076, -6.2579e-01, -5.62e+00, 4.6266e+01, -1.338e+02, 1.9193e+02, -1.3829e+02, 3.9984e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
