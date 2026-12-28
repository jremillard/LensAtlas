"""US8599495B1/embodiment-5: miniature camera lens, 7 elements, 3.74 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.74 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.0341, 0.498, (1.544, 55.9)),
    (-23.5516, 0.03, None),
    (2.62798, 0.22, (1.65, 21.4)),
    (1.62205, 0.426, None),  # 5
    (248.6645, 0.508, (1.544, 55.9)),
    (-44.7427, 0.132, None),
    (4.6253, 0.365, (1.544, 55.9)),
    (24.2818, 0.241, None),
    (-1.59619, 0.25, (1.65, 21.4)),  # 10
    (-2.35731, 0.03, None),
    (3.574, 0.825, (1.544, 55.9)),
    (-2.06324, 0.457, None),
    (-1.89441, 0.32, (1.544, 55.9)),
    (2.83764, 0.35, None),  # 15
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.204, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (2.20625, -1.75513e-02, -3.96576e-02, 8.70611e-02, -1.76322e-01, 1.67677e-01, -7.01622e-02),
    3: (-1.0, 3.06838e-02, 5.61015e-02, -1.1711e-01, 9.72894e-02, -2.38813e-02, -9.74824e-03),
    4: (0.737774, -1.27831e-01, 1.53096e-01, -1.43188e-01, -1.49053e-02, 1.03153e-01, -5.68855e-02),
    5: (-4.6087, -3.6714e-02, 9.1477e-02, -1.02582e-01, 5.13291e-02, -1.57919e-02, 3.40552e-03),
    6: (-8.5, -2.57989e-02, -1.55297e-02, 2.26274e-02, -3.91197e-02, 1.70202e-02, 0.0),
    7: (-1.0, -1.05499e-01, 3.32319e-02, -1.93231e-02, -7.07693e-03, 2.21073e-03, 0.0),
    8: (-12.5015, -1.38805e-01, 4.14127e-03, 1.53781e-02, -1.01486e-02, -9.20265e-03, 4.46565e-03),
    9: (-1.0, -6.34312e-02, -4.60031e-02, 1.1632e-02, -2.46831e-03, -8.59666e-04, 1.7466e-03),
    10: (-3.56188, 2.4211e-01, -3.21783e-01, 2.32868e-01, -1.42663e-01, 5.87983e-02, -9.87907e-03),
    11: (-13.5942, 8.14332e-02, -1.10006e-01, 6.9119e-02, -3.64787e-02, 1.28753e-02, -1.75963e-03),
    12: (-3.39853, -1.07531e-01, 4.54702e-02, -1.84675e-02, 2.21076e-03, -2.65924e-04, 1.12042e-04),
    13: (-4.40903, -1.45461e-02, -1.61418e-02, 2.48627e-02, -1.18993e-02, 2.54456e-03, -2.06928e-04),
    14: (-2.12503, -4.53039e-02, 1.65877e-02, -8.83767e-04, -8.66834e-05, -3.82312e-06, 1.23641e-06),
    15: (-20.0964, -2.63996e-02, 6.43803e-03, -1.44751e-03, 1.6118e-04, -1.33173e-05, 6.78805e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
