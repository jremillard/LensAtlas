"""US8908288B2/embodiment-6: miniature camera lens, 5 elements, 1.57 mm, f/1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.57 / 1.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.98, 0.222, (1.544, 55.9)),  # 1
    (-11.72, 0.065, None),
    (0.0, -0.033, None),  # 3: stop
    (1.697, 0.369, (1.544, 55.9)),
    (-3.172, 0.21, None),  # 5
    (-2.182, 0.22, (1.64, 23.3)),
    (2.608, 0.056, None),
    (-2.641, 0.573, (1.544, 55.9)),
    (-0.509, 0.03, None),
    (0.735, 0.281, (1.535, 56.3)),  # 10
    (0.388, 0.45, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.112, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, -7.6783e-02, 9.4839e-01, -4.3768e+00, 1.3954e+01, -1.3608e+01, 0.0, 0.0),
    2: (3.0, 5.453e-01, -1.4502e+00, 2.0359e+01, -1.1635e+02, 4.0141e+02, 0.0, 0.0),
    4: (1.2855, 3.4767e-01, -2.1323e+00, 7.5543e+00, -2.3521e+00, 0.0, 0.0, 0.0),
    5: (-8.1536, -1.1971e+00, 1.101e+00, -1.305e+01, 4.098e+01, 0.0, 0.0, 0.0),
    6: (-5.1248, -3.0167e+00, 3.0645e+00, -3.755e+01, 2.3477e+02, -3.5785e+02, 0.0, 0.0),
    7: (-50.0, -1.0824e+00, 1.8281e+00, -1.6457e+00, 0.0, 0.0, 0.0, 0.0),
    8: (11.859, 7.0428e-01, -3.1481e+00, 1.5095e+01, -5.076e+01, 1.1348e+02, -1.4168e+02, 7.5345e+01),
    9: (-2.0454, -4.513e-01, -2.2488e-01, 2.7271e+00, -4.7483e+00, 2.664e+00, 1.4039e+01, -1.6781e+01),
    10: (-1.949, -1.3147e+00, 2.5827e+00, -3.7102e+00, 3.6694e+00, -2.3282e+00, 8.5428e-01, -1.371e-01),
    11: (-2.739, -7.4894e-01, 1.4663e+00, -2.0608e+00, 1.8757e+00, -1.0529e+00, 3.2517e-01, -4.1748e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
