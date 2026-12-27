"""US9146379B2/example-5: miniature camera lens, 3 elements, 2.46 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.46 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.052, 0.5, (1.5346, 56.1)),  # 1: stop
    (1.831, 0.187, None),
    (10.417, 0.263, (1.5346, 56.1)),
    (-8.434, 0.359, None),
    (2.051, 0.848, (1.5346, 56.1)),  # 5
    (1.687, 0.12, None),
    (0.0, 0.15, (1.5168, 64.2)),
    (0.0, 0.571, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.62e-02, -3.773e-01, 3.307e+00, -6.735e+00, -9.198e+01, 5.829e+02, -9.753e+02),
    2: (0.0, 2.68e-02, 4.702e-01, -6.25e-01, 4.058e-01, -2.902e+00, 1.633e+01, -1.344e+01),
    3: (0.0, -7.955e-01, 3.973e+00, -1.735e+01, 4.145e+01, -2.692e+01, -3.107e+01, 3.953e+01),
    4: (0.0, -9.554e-01, 2.359e+00, -5.559e+00, 7.551e+00, -2.88e+00, 7.889e+00, -4.91e+00),
    5: (0.0, -6.806e-01, 3.604e-01, -3.493e-01, -1.065e-01, 1.608e-01, 3.38e-01, -1.861e-01),
    6: (0.0, -2.736e-01, 5.938e-02, 6.999e-03, -1.372e-02, -2.128e-03, 3.906e-03, -8.554e-04),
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
