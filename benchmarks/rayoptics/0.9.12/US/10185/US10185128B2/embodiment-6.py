"""US10185128B2/embodiment-6: miniature camera lens, 5 elements, 3.26 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.26 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.241, None),  # 1: stop
    (1.283, 0.462, (1.544, 55.9)),
    (5.409, 0.052, None),
    (12.939, 0.21, (1.639, 23.5)),
    (3.83, 0.314, None),  # 5
    (8.289, 0.24, (1.639, 23.5)),
    (5.1, 0.249, None),
    (-2.685, 0.91, (1.544, 55.9)),
    (-0.632, 0.033, None),
    (5.081, 0.365, (1.535, 55.7)),  # 10
    (0.643, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.917, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.7154, 1.4743e-01, 1.0212e-01, -6.6802e-01, 1.4936e+00, -1.7246e+00, 4.0923e-01, 0.0),
    3: (9.6813, -2.6604e-01, 1.4233e-01, 8.3564e-01, -2.8883e+00, 2.9645e+00, -1.0545e+00, 0.0),
    4: (90.0, -2.7044e-01, 6.3687e-01, 4.014e-01, -2.8359e+00, 3.6111e+00, -1.2021e+00, 0.0),
    5: (24.441, -8.4416e-02, 6.6763e-02, 3.0722e+00, -1.2811e+01, 2.2791e+01, -1.5609e+01, 0.0),
    6: (-42.381, -3.8183e-01, 5.5332e-01, -1.7708e+00, 2.9674e+00, -2.8451e+00, 9.6817e-01, 0.0),
    7: (-22.054, -2.973e-01, 5.9147e-01, -1.4571e+00, 2.5587e+00, -2.7207e+00, 1.5737e+00, -3.815e-01),
    8: (-31.417, -3.118e-01, 5.6324e-01, -1.2642e+00, 2.341e+00, -2.326e+00, 1.1503e+00, -2.2826e-01),
    9: (-4.0809, -3.083e-01, 2.277e-01, -3.3924e-02, -2.4853e-01, 3.1546e-01, -1.397e-01, 2.0966e-02),
    10: (-99.0, -1.4829e-01, 5.065e-02, -2.7591e-03, -1.6058e-03, 3.6884e-04, -3.0823e-05, 8.7886e-07),
    11: (-6.0043, -1.2777e-01, 6.8555e-02, -3.0072e-02, 8.6387e-03, -1.514e-03, 1.4649e-04, -5.9283e-06),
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
