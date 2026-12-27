"""US8441745B2/embodiment-1: miniature camera lens, 4 elements, 1.34 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.34 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.7809, 0.638, (1.544, 55.9)),  # 1
    (8.3899, 0.356, None),
    (0.0, 0.054, None),  # 3: stop
    (-0.91334, 0.363, (1.544, 55.9)),
    (-0.96334, 0.035, None),  # 5
    (1.1631, 0.841, (1.544, 55.9)),
    (-0.44914, 0.128, None),
    (-0.28192, 0.267, (1.634, 23.8)),
    (-0.65109, 0.4, None),
    (0.0, 0.4, (1.516, 64.1)),  # 10
    (0.0, 0.424, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 3.33566e-01, -2.63127e-01, 1.74632e-01, -4.92521e-02, 0.0, 0.0),
    2: (-32.324, 9.24106e-01, -1.69371e+00, 4.06471e+00, -5.90357e+00, 0.0, 0.0),
    4: (2.69685, 6.27396e-02, -2.58577e+00, 7.91749e+01, -8.5944e+02, -4.83399e-08, -3.55905e-08),
    5: (1.83465, -1.72933e+00, 1.39972e+01, -4.95475e+01, 5.30589e+01, -4.66172e-08, -3.4831e-08),
    6: (-35.2711, 4.40605e-01, -6.12107e-01, 8.14502e-01, -2.40426e-01, 0.0, 0.0),
    7: (-2.85653, -8.58778e-01, 1.58898e+00, -6.1768e-01, 7.95198e-01, 0.0, 0.0),
    8: (-2.03259, 5.02242e-01, -8.45251e-01, 1.22365e+00, -6.57895e-01, 0.0, 0.0),
    9: (-3.54738, 1.0724e+00, -1.28394e+00, 7.79848e-01, -2.35826e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
