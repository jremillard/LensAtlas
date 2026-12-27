"""US9244254B2/example-3: miniature camera lens, 3 elements, 2.49 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.49 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.885, 0.372, (1.5346, 56.1)),  # 1: stop
    (1.5, 0.305, None),
    (6.584, 0.311, (1.5346, 56.1)),
    (12.857, 0.316, None),
    (1.986, 0.935, (1.5312, 56)),  # 5
    (1.727, 0.12, None),
    (0.0, 0.15, (1.5168, 64.2)),
    (0.0, 0.46, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.102e-01, 5.464e-01, -1.97e+00, -1.466e+01, 6.107e+01, 3.134e+02, -1.11e+03),
    2: (0.0, 4.084e-02, 2.054e+00, -1.045e+00, -1.485e+01, 7.93e+00, 2.416e+02, -2.945e+02),
    3: (0.0, -8.414e-01, 4.046e+00, -1.674e+01, 3.548e+01, -2.514e+01, -2.261e+00, -1.263e+01),
    4: (0.0, -1.089e+00, 3.083e+00, -7.419e+00, 9.538e+00, -3.42e+00, 1.075e+00, -2.67e+00),
    5: (0.0, -7.161e-01, 3.426e-01, -1.711e-01, -1.885e-01, 3.494e-01, 3.349e-02, -1.004e-01),
    6: (0.0, -2.384e-01, 3.079e-03, 3.764e-02, -1.15e-02, -7.92e-03, 5.229e-03, -8.834e-04),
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
