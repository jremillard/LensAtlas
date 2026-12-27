"""US10656382B2/embodiment-8: wide-angle lens, 5 elements, 1.51 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.51 / 2.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.435, 0.389, (1.544, 56)),  # 1
    (1.33, 0.841, None),
    (0.0, -0.044, None),  # 3: stop
    (1.696, 0.817, (1.544, 56)),
    (-2.702, 0.121, None),  # 5
    (1.784, 0.25, (1.66, 20.4)),
    (1.715, 0.115, None),
    (-7.003, 0.808, (1.544, 56)),
    (-0.795, 0.05, None),
    (1.179, 0.32, (1.66, 20.4)),  # 10
    (0.573, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-29.334, 2.9571e-01, -2.444e-01, 1.7144e-01, -7.7202e-02, 1.3637e-02, 0.0, 0.0),
    2: (-20.923, 1.372e+00, -2.1536e+00, 3.9535e+00, -2.7651e+00, 0.0, 0.0, 0.0),
    4: (-3.1355, 4.3044e-02, -3.2606e-01, 9.8234e-01, -4.417e+00, 0.0, 0.0, 0.0),
    5: (-1.0001, -9.4174e-01, 1.5848e+00, -3.3334e+00, 4.1912e+00, -3.7057e+00, 0.0, 0.0),
    6: (-35.468, -6.3886e-01, -8.0699e-01, 1.2597e+00, -1.2813e+00, -2.3713e-01, 0.0, 0.0),
    7: (-3.2078, -5.3268e-01, 3.0716e-01, -1.1662e-01, 7.9288e-02, -4.2467e-02, 0.0, 0.0),
    8: (-1.0, 9.4445e-02, -3.9404e-01, 8.4018e-01, -9.878e-01, 6.1182e-01, -1.4104e-01, 0.0),
    9: (-4.3868, -8.5004e-01, 2.481e+00, -5.8075e+00, 8.5429e+00, -7.3425e+00, 3.4194e+00, -6.4937e-01),
    10: (-16.42, -5.9618e-01, 4.0417e-01, -4.3957e-01, 5.9587e-01, -5.3247e-01, 2.3628e-01, -3.7447e-02),
    11: (-4.2946, -4.6913e-01, 5.2692e-01, -4.1955e-01, 2.197e-01, -7.2826e-02, 1.3558e-02, -1.0701e-03),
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
