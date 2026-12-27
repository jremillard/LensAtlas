"""US9411134B1/embodiment-5: miniature camera lens, 5 elements, 2.65 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.65 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.088, None),  # 1: stop
    (1.201, 0.24, (1.639, 23.5)),
    (0.974, 0.069, None),
    (1.792, 0.409, (1.544, 55.9)),
    (-1.727, 0.03, None),  # 5
    (6.624, 0.24, (1.639, 23.5)),
    (2.41, 0.483, None),
    (-1.081, 0.4, (1.639, 23.5)),
    (-1.606, 0.03, None),
    (0.839, 0.5, (1.544, 55.9)),  # 10
    (0.844, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.248, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.4309, 2.4356e-02, -3.3591e-01, -5.92e-01, 1.1825e+00, -2.0658e+00, 0.0, 0.0),
    3: (-2.6651, 1.028e-02, -6.4708e-01, 1.7915e+00, -4.7084e+00, -5.8453e-01, 0.0, 0.0),
    4: (-7.8242, 9.9178e-02, -1.8414e-02, 7.1031e-01, -2.9093e-01, -1.5156e+00, -8.9499e-01, 0.0),
    5: (-90.0, -1.8298e+00, 1.4023e+01, -8.3871e+01, 3.4324e+02, -8.6297e+02, 1.2084e+03, -7.0439e+02),
    6: (-90.0, -1.8494e-01, 2.8916e-01, -1.0212e-01, -7.2522e-01, 1.6311e+00, -1.5003e+00, 0.0),
    7: (-7.0093, -1.5937e-01, -2.7711e-03, -5.1237e-01, 1.2537e+00, -1.9641e+00, 9.709e-01, 0.0),
    8: (-23.589, -8.665e-01, 6.5529e+00, -3.8846e+01, 1.3033e+02, -2.4969e+02, 2.4738e+02, -9.7186e+01),
    9: (-2.5141, 2.5073e-01, -1.3169e+00, 2.2307e+00, -4.9209e-01, -3.2399e+00, 3.8488e+00, -1.2972e+00),
    10: (-2.0748, -4.6362e-01, 2.0106e-01, 2.673e-01, -4.5566e-01, 2.7768e-01, -7.8995e-02, 8.7553e-03),
    11: (-2.3322, -3.0604e-01, 2.1369e-01, -8.3745e-02, 1.0813e-02, 2.35e-03, -8.3535e-04, 6.0831e-05),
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
