"""US9667847B2/embodiment-2: miniature camera lens, 4 elements, 3.95 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.95 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.149, None),  # 1: stop
    (1.142, 0.701, (1.544, 55.9)),
    (-8.727, 0.05, None),
    (3.342, 0.313, (1.639, 23.5)),
    (1.205, 0.425, None),  # 5
    (-3.878, 1.089, (1.639, 23.5)),
    (-4.511, 0.139, None),
    (-3.238, 0.839, (1.583, 30.2)),
    (-68.759, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.171, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.4295, 1.9019e-01, -1.6829e-02, -1.106e-01, 2.0033e-01, 1.0399e-02, -3.0274e-01),
    3: (22.251, -4.7225e-03, 2.5016e-02, 1.6666e-01, -8.0387e-01, 4.2018e-01, 3.6657e-02),
    4: (-25.19, -4.2018e-02, -3.76e-03, 1.3782e+00, -4.8732e+00, 6.975e+00, -4.3913e+00),
    5: (-0.31796, -6.8729e-02, 2.4235e-01, 1.9957e+00, -7.7718e+00, 2.1443e+01, -2.2285e+01),
    6: (1.7727, -1.0438e-01, -2.5642e-01, 2.0929e+00, -9.899e+00, 2.4639e+01, -2.4691e+01),
    7: (21.06, 1.2414e-01, -2.105e-01, 8.5779e-01, -1.1464e+00, 1.0898e+00, -5.474e-01),
    8: (-30.25, -4.2198e-02, -2.9854e-01, 1.2212e+00, -1.8241e+00, 1.6359e+00, -6.8817e-01),
    9: (-50.0, -6.7034e-03, -2.2588e-01, 3.7626e-01, -3.4953e-01, 1.7082e-01, -3.4359e-02),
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
# From surface 9, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
