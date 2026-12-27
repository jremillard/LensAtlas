"""US9244254B2/example-5: miniature camera lens, 3 elements, 2.54 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.54 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.014, 0.516, (1.5346, 56.1)),  # 1: stop
    (1.737, 0.206, None),
    (-66.072, 0.32, (1.5346, 56.1)),
    (-7.586, 0.401, None),
    (1.816, 0.834, (1.5346, 56.1)),  # 5
    (1.775, 0.12, None),
    (0.0, 0.15, (1.5168, 64.2)),
    (0.0, 0.577, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.07e-02, 6.298e-01, -3.426e+00, -1.689e+01, 8.129e+01, 3.015e+02, -1.175e+03),
    2: (0.0, -3.556e-02, 3.876e-01, 3.229e+00, -1.028e+01, -2.119e+01, 1.38e+02, -1.51e+02),
    3: (0.0, -1.002e+00, 4.153e+00, -1.689e+01, 3.589e+01, -1.958e+01, 1.054e+01, -6.462e+01),
    4: (0.0, -1.053e+00, 2.855e+00, -7.483e+00, 1.004e+01, -2.327e+00, 1.869e+00, -3.86e+00),
    5: (0.0, -6.588e-01, 3.478e-01, -1.78e-01, -2.327e-01, 3.026e-01, 1.966e-02, -6.249e-02),
    6: (0.0, -2.639e-01, 2.456e-02, 2.993e-02, -1.217e-02, -7.583e-03, 5.34e-03, -9.198e-04),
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
