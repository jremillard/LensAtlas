"""US9482844B2/embodiment-5: miniature camera lens, 5 elements, 3.54 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.54 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.298, None),  # 1: stop
    (1.374, 0.592, (1.544, 55.9)),
    (7.541, 0.056, None),
    (7.92, 0.22, (1.639, 23.5)),
    (2.561, 0.336, None),  # 5
    (10.078, 0.24, (1.639, 23.5)),
    (8.806, 0.284, None),
    (-4.559, 0.632, (1.544, 55.9)),
    (-1.149, 0.607, None),
    (-5.251, 0.3, (1.544, 55.9)),  # 10
    (1.678, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.241, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.6219, 1.8105e-01, -1.2083e-01, 4.2925e-01, -1.131e+00, 1.5668e+00, -8.5912e-01, 0.0),
    3: (-93.743, -2.465e-01, 5.3964e-01, 7.1018e-02, -1.9078e+00, 2.2802e+00, -9.7615e-01, 0.0),
    4: (-31.838, -4.2193e-01, 1.3376e+00, -1.7123e+00, 7.0064e-01, -6.3333e-02, 0.0, 0.0),
    5: (-12.312, -1.2059e-01, 7.8209e-01, -9.6635e-01, 4.9877e-01, 5.3517e-02, 0.0, 0.0),
    6: (-1.6184, -3.6576e-01, 1.1966e-01, -1.462e-01, 2.7268e-01, -5.7145e-02, 0.0, 0.0),
    7: (3.1182, -2.6668e-01, 8.83e-02, -5.2913e-02, 6.835e-02, -2.412e-03, 0.0, 0.0),
    8: (4.0658, -3.2013e-04, 9.2447e-02, -4.8024e-02, 1.045e-02, -1.1006e-03, 0.0, 0.0),
    9: (-2.6749, -4.9289e-02, 1.6521e-02, 9.8059e-02, -6.7764e-02, 1.6256e-02, -1.1633e-03, -5.3969e-05),
    10: (3.5801, -2.1612e-01, 2.4255e-01, -1.726e-01, 7.3629e-02, -1.7443e-02, 2.1356e-03, -1.059e-04),
    11: (-12.619, -1.1262e-01, 7.8728e-02, -4.0422e-02, 1.2419e-02, -2.2561e-03, 2.2316e-04, -9.1479e-06),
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
# From surface 11, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
