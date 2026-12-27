"""US8724235B2/embodiment-7: miniature camera lens, 3 elements, 1.99 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.99 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.417, 0.482, (1.544, 55.9)),  # 1
    (-0.93694, -0.087, None),
    (0.0, 0.507, None),  # 3: stop
    (-0.50968, 0.266, (1.65, 21.4)),
    (-0.7359, 0.198, None),  # 5
    (1.39932, 0.554, (1.535, 56.3)),
    (1.13143, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-50.0, -5.56938e-01, -1.79405e+00, 4.28188e+00, -2.09655e+01, 2.02833e+01, -1.3319e+02, 3.62824e+01),
    2: (-1.96881, -7.15717e-01, 5.05666e-01, -3.40098e+00, 6.67002e+00, -4.31657e-03, -1.46201e-02, -1.2963e-02),
    4: (-3.84047, -1.30584e+00, 6.71079e+00, 2.67933e+01, -1.70201e+02, 2.33924e+02, -4.51868e-03, -7.38444e-02),
    5: (-2.21835, -3.53436e-02, -3.57928e-02, 9.32129e+00, 2.50918e+01, -1.74577e+02, 2.4234e+02, -7.57803e+01),
    6: (-3.7241, -9.51276e-01, 1.06039e+00, -7.55228e-01, 5.54147e-01, -7.41607e-02, -3.09409e-01, -6.56022e-01),
    7: (-3.03751, -5.29213e-01, 4.86785e-01, -2.74492e-01, 2.1823e-02, 3.34304e-02, 7.54967e-03, -1.55608e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
