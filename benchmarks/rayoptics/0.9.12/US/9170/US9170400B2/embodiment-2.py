"""US9170400B2/embodiment-2: miniature camera lens, 6 elements, 4.82 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.82 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.615, 0.57, (1.544, 55.9)),  # 1
    (6.603, 0.11, None),
    (0.0, 0.463, None),  # 3: stop
    (4.523, 0.364, (1.65, 21.4)),
    (3.142, 0.441, None),  # 5
    (4.377, 0.404, (1.544, 55.9)),
    (4.001, 0.207, None),
    (169.595, 0.788, (1.544, 55.9)),
    (-1.607, 0.288, None),
    (-1.52, 0.728, (1.544, 55.9)),  # 10
    (-1.272, 0.279, None),
    (12.601, 0.45, (1.535, 55.7)),
    (1.247, 0.7, None),
    (0.0, 0.37, (1.517, 64.2)),
    (0.0, 0.549, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.0744, -7.8194e-03, 7.669e-04, -2.0448e-03, -2.6932e-04, 7.9096e-04, -4.6084e-04),
    2: (-1.0, -1.174e-02, -4.2235e-04, 8.7266e-04, -1.494e-03, -2.9129e-04, 4.3524e-05),
    4: (-15.187, -4.9118e-02, -6.9412e-03, -4.1732e-03, 1.9325e-03, 2.9683e-04, -3.8695e-04),
    5: (-6.9369, -3e-02, -5.5635e-03, 1.4667e-03, -9.1372e-05, 6.1184e-05, -8.5484e-06),
    6: (-20.0, 1.5168e-03, 4.2342e-04, 8.9049e-04, -3.9118e-04, 4.5066e-05, -1.952e-06),
    7: (-17.338, -3.0542e-03, -1.8491e-03, 3.3753e-04, -5.3834e-05, 4.9765e-06, 0.0),
    8: (-1095.3, -2.2986e-03, 5.2941e-04, -8.2626e-04, 5.0398e-04, -5.8274e-05, -3.3573e-07),
    9: (-3.4591, 1.0686e-02, 2.4739e-03, 2.1023e-04, -1.0201e-05, -6.265e-06, 0.0),
    10: (-4.6565, 2.6607e-02, -4.5253e-04, -1.0396e-03, 7.4467e-05, 1.5477e-05, -4.3424e-06),
    11: (-4.5963, -1.7951e-02, 4.6034e-03, -8.1033e-04, 1.6355e-04, -4.0912e-06, -1.5539e-06),
    12: (-1.0, -5.6727e-02, 1.8753e-03, 9.0096e-04, -4.0936e-05, -5.4388e-06, 2.2647e-07),
    13: (-5.2235, -2.6766e-02, 3.729e-03, -3.7094e-04, 1.6742e-05, -8.2782e-08, -1.3166e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
