"""US10215962B2/embodiment-8: miniature camera lens, 6 elements, 1.38 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.38 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.891, 0.8, (1.545, 56)),  # 1
    (0.888, 2.476, None),
    (-23.256, 0.6, (1.614, 26)),
    (47.619, 0.291, None),
    (-5.867, 1.5, (1.639, 23.5)),  # 5
    (-2.159, -0.05, None),
    (0.0, 0.425, None),  # 7: stop
    (3.552, 1.463, (1.544, 55.9)),
    (-1.514, 0.041, None),
    (-1.141, 0.58, (1.66, 20.4)),  # 10
    (41.045, 0.085, None),
    (2.148, 1.978, (1.544, 56)),
    (-5.045, 0.964, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.691, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.216, -4.1923e-03, 2.856e-04, -7.4936e-06, 8.0354e-08, 0.0, 0.0, 0.0),
    2: (-1.0135, 2.0928e-02, 2.0054e-02, -4.1515e-03, 0.0, 0.0, 0.0, 0.0),
    3: (9.0315, -1.4968e-02, 2.9433e-03, -2.3914e-02, 2.1165e-02, -6.6016e-03, 7.1592e-04, 0.0),
    4: (8.1143, 8.4641e-03, 7.8944e-02, -2.0987e-01, 2.8587e-01, -1.9004e-01, 5.4016e-02, 0.0),
    5: (-68.326, -5.7257e-02, 4.6433e-02, -8.5164e-02, 6.0398e-02, -2.295e-02, 0.0, 0.0),
    6: (-8.7608, -1.5184e-01, 1.0168e-01, -8.8833e-02, 5.1596e-02, -1.2634e-02, 0.0, 0.0),
    8: (-60.771, 9.122e-02, -2.2164e-01, 2.7872e-01, -2.022e-01, 5.682e-02, 0.0, 0.0),
    9: (-0.37002, -3.712e-01, 7.6333e-01, -7.2476e-01, 3.724e-01, -1.0548e-01, 1.3471e-02, 0.0),
    10: (-1.3504, -1.1324e-01, 3.5908e-01, -3.4955e-01, 1.4566e-01, -2.6022e-02, 1.6551e-03, 0.0),
    11: (70.471, 1.3024e-01, -1.2152e-01, 7.9445e-02, -3.8363e-02, 1.2154e-02, -2.2028e-03, 1.7095e-04),
    12: (-8.9061, 3.3954e-03, 2.7158e-03, -1.0443e-03, 2.7094e-05, 9.4809e-05, -2.2735e-05, 1.5791e-06),
    13: (-6.1143, -5.284e-02, 2.8573e-02, -1.3746e-02, 5.3314e-03, -1.3257e-03, 1.8741e-04, -1.1195e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
