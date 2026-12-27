"""US9638893B2/embodiment-2: miniature camera lens, 3 elements, 2.411 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 2.411 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.840352226, 0.468, (1.535, 56.07)),  # 1
    (2.271975602, 0.148, None),
    (0.0, 0.277, None),  # 3: stop
    (-1.157324239, 0.349, (1.642, 22.46)),
    (-1.968404008, 0.221, None),  # 5
    (1.151874235, 0.559, (1.544, 56.09)),
    (1.338105159, 0.123, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2019203, 3.944883e-02, 4.774062e-01, -1.52878e+00, 5.133947e+00, -6.250496e+00, 1.068803e+00, 7.995491e+00),
    2: (15.28275, -1.67049e-01, 3.857435e+00, -7.091408e+01, 6.365801e+02, -3.141002e+03, 7.962834e+03, -8.268637e+03),
    4: (3.743939, -4.266331e-01, -1.423859e+00, 4.119587e+01, -3.456462e+02, 1.495452e+03, -2.747802e+03, 1.443133e+03),
    5: (-12.07814, -1.696843e+00, 5.164775e+00, -1.445541e+01, 2.876958e+01, -2.6624e+01, 1.661634e+01, -1.327827e+01),
    6: (-12.7686, -7.396546e-01, 4.449101e-01, 2.622372e-01, -2.510946e-01, -1.04803e-01, 1.462137e-01, -3.676651e-02),
    7: (-3.034004, -5.308488e-01, 4.374142e-01, -3.111192e-01, 1.354257e-01, -2.652902e-02, -1.203306e-03, 7.805611e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
