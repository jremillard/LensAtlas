"""US9817211B2/embodiment-2: miniature camera lens, 4 elements, 1.989 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.989 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (0.0, 0.0, None),  # 2: stop
    (2.47, 0.529, (1.535, 56)),
    (-1.758, 0.244, None),
    (-0.995, 0.245, (1.634, 23.9)),  # 5
    (-1.986, 0.082, None),
    (-1.526, 0.53, (1.535, 56)),
    (-0.76, 0.03, None),
    (1.137, 0.474, (1.634, 23.9)),
    (0.686, 0.796, None),  # 10
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.061, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-22.925, -3.06e-03, -5.8881e-01, -1.2657e-01, -6.7867e+00, 3.6137e+01, -7.8194e+01),
    4: (3.1307, -4.4e-01, 4.7018e-01, -3.1337e+00, 9.9512e+00, -1.523e+01, 6.6926e+00),
    5: (-0.41132, -8.835e-01, 1.1033e+00, 2.5711e+00, -7.6703e+00, 9.3442e+00, -3.1733e+00),
    6: (2.062, -4.595e-02, 1.1127e-02, 1.7646e-02, -2.291e-02, -1.317e-02, 3.0368e-01),
    7: (-2.1297, 1.0452e+00, -2.8541e+00, 4.9397e+00, -6.4412e+00, 5.4974e+00, -1.9679e+00),
    8: (-2.1956, 5.7103e-02, -5.064e-01, 1.8558e+00, -3.4158e+00, 3.1666e+00, -1.0665e+00),
    9: (-0.99468, -4.9041e-01, 1.1823e-01, 1.6698e-01, -3.6301e-01, 3.0289e-01, -1.0536e-01),
    10: (-3.6855, -1.9635e-01, 9.7398e-02, -3.959e-02, 1.106e-02, -2.9e-03, 3.95e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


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
