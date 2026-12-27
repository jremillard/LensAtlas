"""US9146379B2/example-2: miniature camera lens, 3 elements, 2.33 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.33 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.099, 0.371, (1.5346, 56.1)),  # 1: stop
    (3.392, 0.271, None),
    (-17.237, 0.254, (1.5346, 56.1)),
    (-8.425, 0.289, None),
    (2.075, 0.875, (1.5346, 56.1)),  # 5
    (1.706, 0.1, None),
    (0.0, 0.15, (1.5168, 64.2)),
    (0.0, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.162e-01, 1.033e+00, -3.525e+00, -2.047e+01, 8.529e+01, 2.024e+02, -9.032e+02),
    2: (0.0, -8.692e-02, -8.742e-01, 5.701e+00, -1.94e+01, -1.355e+01, 1.751e+02, -2.751e+02),
    3: (0.0, -8.135e-01, 3.079e+00, -1.528e+01, 4.265e+01, -2.764e+01, -3.542e+01, -2.469e+00),
    4: (0.0, -9.811e-01, 2.564e+00, -6.637e+00, 1.153e+01, -2.754e-01, 7.934e+00, -2.627e+01),
    5: (0.0, -7.403e-01, 2.555e-01, -9.664e-02, -5.662e-02, 3.46e-01, -1.915e-02, -1.174e-01),
    6: (0.0, -2.617e-01, 3.157e-02, 2.848e-02, -1.494e-02, -5.825e-03, 5.284e-03, -1.014e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
