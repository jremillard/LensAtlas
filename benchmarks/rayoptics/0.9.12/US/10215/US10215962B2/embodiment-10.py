"""US10215962B2/embodiment-10: miniature camera lens, 6 elements, 1.22 mm, f/2.33. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.22 / 2.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.866, 0.8, (1.545, 56.1)),  # 1
    (0.888, 2.128, None),
    (16.393, 1.01, (1.66, 20.4)),
    (-7.879, 0.253, None),
    (-2.692, 1.357, (1.639, 23.3)),  # 5
    (-2.211, -0.061, None),
    (0.0, 0.295, None),  # 7: stop
    (3.182, 1.455, (1.544, 56)),
    (-1.298, 0.035, None),
    (-1.087, 0.62, (1.66, 20.4)),  # 10
    (-16.427, 0.158, None),
    (2.201, 1.453, (1.544, 56)),
    (-8.516, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.718, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.5703, -5.3861e-03, 3.477e-04, -9.4205e-06, 1.051e-07, 0.0, 0.0, 0.0),
    2: (-1.0485, 5.407e-02, -2.6766e-04, -4.6776e-04, 0.0, 0.0, 0.0, 0.0),
    3: (90.0, -1.9294e-02, -8.9898e-03, 2.5473e-03, -2.0136e-03, 1.4081e-03, -2.7672e-04, 0.0),
    4: (1.7183, 2.8838e-02, -3.2392e-02, 3.5308e-02, -1.861e-02, 5.1284e-03, 1.8579e-03, 0.0),
    5: (-18.556, -6.9064e-02, 6.1406e-02, -5.6352e-02, 3.4932e-02, -9.13e-03, 0.0, 0.0),
    6: (-8.7733, -1.0327e-01, 6.4912e-02, -5.4175e-02, 3.7146e-02, -1.3259e-02, 0.0, 0.0),
    8: (-37.799, 1.0852e-01, -2.0215e-01, 2.1833e-01, -1.5214e-01, 4.0983e-02, 0.0, 0.0),
    9: (-0.5144, -1.6256e-01, 3.0256e-01, -2.021e-01, 4.9132e-02, 1.26e-03, -1.3563e-03, 0.0),
    10: (-1.4674, 2.7544e-02, -3.8089e-02, 1.3371e-01, -1.6254e-01, 7.7681e-02, -1.2843e-02, 0.0),
    11: (-45.129, 1.5486e-01, -1.6781e-01, 1.1851e-01, -5.6387e-02, 1.6454e-02, -2.6557e-03, 1.8197e-04),
    12: (-4.2268, -6.5415e-03, 2.8442e-03, -7.2982e-03, 6.7542e-03, -3.3734e-03, 8.0306e-04, -7.0105e-05),
    13: (-0.9723, -3.5047e-02, 3.0881e-02, -2.2227e-02, 9.236e-03, -2.2369e-03, 2.6183e-04, -7.845e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
