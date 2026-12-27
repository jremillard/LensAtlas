"""US8451545B2/embodiment-2: miniature camera lens, 5 elements, 4.35 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.35 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.727753, 0.541, (1.535, 56.3)),  # 1
    (15.933402, 0.035, None),
    (0.0, 0.08, None),  # 3: stop
    (3.249075, 0.286, (1.65, 21.4)),
    (1.761559, 0.458, None),  # 5
    (24.574178, 0.43, (1.544, 55.9)),
    (-8.473051, 0.62, None),
    (-8.716875, 1.184, (1.535, 56.3)),
    (-0.781277, 0.179, None),
    (-1.067128, 0.317, (1.535, 56.3)),  # 10
    (1.828325, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.425, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.862368, -1.3249e-02, 5.88593e-04, 3.42438e-02, -7.43772e-02, 7.09448e-02, -7.92872e-03),
    2: (5.03972, -5.46477e-02, 1.24941e-01, 1.21832e-01, -2.35714e-01, -4.32324e-01, 8.6394e-01),
    4: (1.34511, -2.06567e-01, 3.2376e-01, -1.65624e-01, -3.21678e-01, 4.45872e-01, -4.62328e-02),
    5: (2.07894, -2.11677e-01, 2.0688e-01, -2.09507e-01, 3.69034e-02, -1.8813e-02, 2.34558e-02),
    6: (-1.0, -7.40816e-02, 6.85023e-03, 5.65475e-02, -3.50569e-02, 1.9861e-02, -4.6046e-03),
    7: (0.947271, -8.43459e-02, 1.71494e-02, -7.09279e-03, 1.3066e-02, 1.22688e-03, 5.57775e-05),
    8: (28.0851, -9.6518e-02, 2.19387e-02, -2.08083e-02, -1.35422e-04, 1.0271e-03, 4.81718e-05),
    9: (-3.9516, -7.62128e-02, 3.1147e-02, -1.27134e-02, 7.65966e-04, 4.85624e-04, -2.40581e-05),
    10: (-10.3679, -4.05789e-02, 3.18188e-03, 1.7122e-03, -2.1595e-04, 9.12256e-06, -1.12423e-06),
    11: (-10.1984, -3.56431e-02, 5.43609e-03, -8.10968e-04, 2.8394e-05, 5.43291e-06, -2.92442e-07),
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
