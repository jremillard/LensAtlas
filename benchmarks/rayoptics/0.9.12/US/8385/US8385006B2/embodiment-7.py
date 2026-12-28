"""US8385006B2/embodiment-7: miniature camera lens, 6 elements, 4.68 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.68 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (2.22582, 0.604, (1.544, 55.9)),
    (-6.0772, 0.1, None),
    (-6.1131, 0.3, (1.583, 30.2)),
    (-11.473, 0.12, None),  # 5
    (-15.0984, 0.514, (1.614, 25.6)),
    (4.854, 0.83, None),
    (-3.1528, 0.653, (1.53, 55.8)),
    (-2.9728, 0.07, None),
    (1.76945, 0.76, (1.53, 55.8)),  # 10
    (1.55647, 0.15, None),
    (1.88508, 0.398, (1.544, 55.9)),
    (1.7966, 0.7, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.303, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.583973, -4.14624e-03, -3.54169e-03, -1.95943e-02, -1.24628e-03, 0.0, 0.0),
    3: (-29.8477, -1.70915e-02, -3.32882e-02, -1.34697e-02, 1.10383e-02, 0.0, 0.0),
    4: (-47.1281, -5.19255e-03, -2.46471e-02, -1.55784e-03, 1.905e-02, -2.92656e-03, 0.0),
    5: (-20.3759, -6.53804e-04, -2.06015e-03, -3.34624e-03, -4.31693e-03, 0.0, 0.0),
    6: (92.0, -3.89573e-03, 7.30086e-04, -1.11769e-03, -2.82471e-03, 0.0, 0.0),
    7: (2.48916, 2.8939e-02, -3.42085e-02, 3.77118e-02, -1.88636e-02, 4.80075e-03, 0.0),
    8: (-37.0959, 3.24609e-02, -4.2402e-02, 1.92455e-02, -4.53275e-03, -2.2403e-04, 0.0),
    9: (0.235999, -1.38094e-02, 2.17481e-02, -4.0265e-03, -4.99926e-04, 1.32531e-04, 0.0),
    10: (-10.0066, -6.13008e-02, 1.75182e-02, -5.06676e-04, -8.74977e-04, 1.18803e-04, -2.30728e-06),
    11: (-26.8667, -2.62884e-02, 7.49911e-03, -1.81117e-03, 1.2793e-04, -4.19196e-06, 0.0),
    12: (-44.5133, -1.3433e-02, 1.04975e-03, 1.85372e-05, 6.27454e-06, 1.14756e-06, -2.61808e-07),
    13: (-4.77362, -2.6149e-02, 2.69538e-03, -9.63136e-06, -7.02519e-06, 4.11247e-07, -8.37336e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
