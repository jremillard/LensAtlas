"""US9835828B2/embodiment-6: miniature camera lens, 5 elements, 2.868 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.868 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (256.4659, 8.0, (1.617998, 63.3959)),  # 1
    (6.29582, 10.61773, None),
    (-16.8718, 3.690573, (1.607, 26.6)),
    (29.3861, 0.088815, None),
    (0.0, 0.12187, None),  # 5: stop
    (9.57049, 2.045365, (1.565, 58)),
    (-6.19802, 0.058139, None),
    (3.86559, 2.902047, (1.565, 58)),
    (-5.3534, 0.130267, None),
    (-6.17983, 0.480965, (1.65, 21.4)),  # 10
    (4.55617, 0.7, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 2.450981, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (34.903102, -1.92768e-03, 1.06277e-05, 5.66631e-05, -8.68624e-06, 7.43485e-07, -5.21505e-12),
    4: (50.0, -8.60884e-04, 1.47712e-04, 1.92867e-04, -2.21699e-05, -6.32108e-08, 1.64885e-08),
    6: (-19.218092, 2.69932e-03, -4.59967e-04, 1.51443e-04, -9.24736e-06, 1.2499e-11, -2.6671e-16),
    7: (-1.166364, -1.91005e-03, -4.59532e-05, 5.91876e-10, 2.21519e-06, 2.86041e-07, -4.12385e-08),
    8: (-0.418646, -8.46687e-04, 2.39114e-04, 9.85747e-06, 4.02814e-07, 2.64171e-07, 7.22658e-09),
    9: (-3.009454, -2.34919e-03, 1.69925e-03, -1.38847e-04, -5.5609e-05, 1.30969e-05, -5.48989e-07),
    10: (3.790631, 2.06907e-03, 3.54119e-04, -2.05407e-04, 1.47078e-05, -2.46793e-06, 5.79422e-07),
    11: (2.625393, 6.52888e-03, -1.86925e-03, 9.27484e-05, -2.92548e-05, 6.02923e-06, -1.11235e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
