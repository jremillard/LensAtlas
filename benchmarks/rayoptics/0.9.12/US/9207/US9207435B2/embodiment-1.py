"""US9207435B2/embodiment-1: miniature camera lens, 5 elements, 3.66 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.66 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.313, None),  # 1: stop
    (1.311, 0.57, (1.544, 55.9)),
    (11.816, 0.055, None),
    (-11.228, 0.251, (1.64, 23.3)),
    (6.402, 0.366, None),  # 5
    (7.335, 0.266, (1.64, 23.3)),
    (9.729, 0.54, None),
    (-12.373, 0.363, (1.64, 23.3)),
    (31.023, 0.07, None),
    (1.998, 0.922, (1.544, 55.9)),  # 10
    (1.496, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.225, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0098077, -2.3323e-02, 1.187e-01, -3.7649e-01, 5.2433e-01, -3.9212e-01, 2.8611e-02, 0.0),
    3: (-1.0, -7.7742e-02, -2.5842e-01, 1.1929e+00, -2.2539e+00, 1.9895e+00, -7.0385e-01, 0.0),
    4: (4.7208, -6.0424e-02, 4.6781e-02, 7.5647e-01, -1.8375e+00, 1.9821e+00, -7.4115e-01, 0.0),
    5: (1.8728, 1.8926e-02, 2.1114e-01, -1.7898e-02, 3.2432e-02, -2.8787e-01, 5.3567e-01, 0.0),
    6: (-18.917, -1.7775e-01, -2.5421e-01, -8.659e-02, 3.1521e+00, -9.0201e+00, 1.0258e+01, -4.1666e+00),
    7: (-24.928, -1.5324e-01, 7.3889e-03, -8.7548e-01, 2.9868e+00, -4.5338e+00, 3.3158e+00, -9.1257e-01),
    8: (-17.129, 3.6368e-01, -7.4219e-01, 7.9032e-01, -6.0328e-01, 2.6133e-01, -6.0577e-02, 7.0919e-03),
    9: (-1.0, 1.5016e-01, -2.0451e-01, 1.207e-01, -5.8364e-02, 2.0881e-02, -4.1847e-03, 3.3573e-04),
    10: (-1.088, -3.8828e-01, 2.5343e-01, -1.0126e-01, 2.6082e-02, -4.1733e-03, 3.769e-04, -1.4698e-05),
    11: (-3.6899, -1.7443e-01, 1.088e-01, -5.43e-02, 1.7585e-02, -3.368e-03, 3.4142e-04, -1.3985e-05),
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
