"""US8405755B2/embodiment-3: miniature camera lens, 4 elements, 3.08 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.08 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.028, None),  # 1: stop
    (1.58545, 0.501, (1.53, 55.8)),
    (-18.4162, 0.573, None),
    (-0.89091, 0.309, (1.632, 23.4)),
    (-2.13532, 0.1, None),  # 5
    (4.3104, 0.674, (1.53, 55.8)),
    (-2.53232, 0.176, None),
    (0.94954, 0.394, (1.53, 55.8)),
    (0.7415, 0.55, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.13, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.122, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.96182, -1.35894e-02, -2.50349e-01, 9.93674e-01, -3.3905e+00, 2.23286e+00, 5.84747e+00, -1.30277e+01),
    3: (0.0, -1.64202e-01, -1.38641e-01, -3.65356e-01, 7.58137e-01, -2.08728e+00, 2.47794e+00, -2.59358e+00),
    4: (-4.47015, -8.90354e-01, 1.88836e+00, -3.61231e+00, 5.85314e+00, -5.91359e+00, 4.30698e+00, -2.81335e+00),
    5: (0.0, -3.02958e-01, 9.17413e-01, -1.37783e+00, 1.83475e+00, -1.44482e+00, 6.4393e-01, -1.46605e-01),
    6: (5.45995, -7.18824e-02, 1.34612e-01, -1.47122e-01, 6.26038e-02, 2.10354e-03, -9.79566e-03, 2.12813e-03),
    7: (0.0, 6.36671e-02, 4.03373e-02, -4.52628e-02, 9.93237e-03, 2.47722e-03, -7.06908e-04, -8.18869e-05),
    8: (-2.67293, -2.2526e-01, 1.22742e-01, -5.83038e-02, 1.83882e-02, -2.78382e-03, 1.44858e-04, 1.48342e-06),
    9: (-2.49671, -1.62265e-01, 7.46981e-02, -2.4853e-02, 3.05261e-03, 6.45337e-04, -2.49317e-04, 2.49209e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
