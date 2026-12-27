"""US12366728B2/embodiment-4: wide-angle lens, 5 elements, 1.235 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.235 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.319, 0.352, (1.535, 55.79)),  # 1
    (0.73, 0.342, None),
    (0.994, 0.594, (1.661, 20.37)),
    (1.651, 0.238, None),
    (0.0, 0.018, None),  # 5: stop
    (3.088, 0.846, (1.535, 55.79)),
    (-0.904, 0.05, None),
    (-2.071, 0.346, (1.661, 20.4)),
    (-100.0, 0.393, None),
    (0.813, 0.769, (1.535, 55.788)),  # 10
    (1.624, 0.307, None),
    (0.0, 0.211, (1.517, 64.167)),
    (0.0, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (40.18, 1.465e-01, -2.381e-01, 2.341e-01, -1.371e-01, 4.756e-02, -8.317e-03, 9.077e-05, 2.022e-04, -2.276e-05),
    2: (-1.274, 3.954e-01, -1.733e+00, 7.693e+00, -3.095e+01, 7.797e+01, -1.082e+02, 7.499e+01, -1.615e+01, -3.919e+00),
    3: (0.06809, -3.368e-02, -6.819e-01, 5.813e+00, -3.298e+01, 1.129e+02, -2.12e+02, 1.998e+02, -6.014e+01, -1.797e+01),
    4: (5.968, -1.434e-02, 9.135e+00, -1.816e+02, 2.279e+03, -1.742e+04, 8.201e+04, -2.302e+05, 3.492e+05, -2.175e+05),
    6: (-0.4996, 2.843e-01, -1.856e+01, 7.277e+02, -1.686e+04, 2.386e+05, -2.088e+06, 1.099e+07, -3.174e+07, 3.85e+07),
    7: (0.2119, -3.288e-01, 3.072e+00, -1.928e+01, 5.661e+01, -9.732e+01, 1.015e+02, -5.035e+01, 0.0, 0.0),
    8: (-3.119, -1.383e+00, 1.284e+01, -1.021e+02, 5.568e+02, -2.147e+03, 5.58e+03, -9.221e+03, 8.723e+03, -3.579e+03),
    9: (99.0, -1.479e+00, 7.201e+00, -2.878e+01, 8.473e+01, -1.761e+02, 2.468e+02, -2.201e+02, 1.124e+02, -2.496e+01),
    10: (-4.203, -1.607e-01, 2.353e-01, -3.579e-01, 4.205e-01, -3.735e-01, 2.343e-01, -9.672e-02, 2.295e-02, -2.312e-03),
    11: (-6.315, -1.509e-01, 1.577e-01, -1.317e-01, 6.259e-02, -5.833e-03, -1.045e-02, 5.625e-03, -1.189e-03, 9.498e-05),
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
