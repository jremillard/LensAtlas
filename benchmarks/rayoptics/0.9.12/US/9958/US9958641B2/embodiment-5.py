"""US9958641B2/embodiment-5: miniature camera lens, 4 elements, 2.701 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.701 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.158747547, 8.0, (1.661, 20.4)),  # 1
    (1.82361617, 6.69, None),
    (0.0, 0.143, None),  # 3: stop
    (-42.98520341, 1.079, (1.565, 58)),
    (-2.998039358, 0.229, None),  # 5
    (-1.186191791, 0.786, (1.661, 20.4)),
    (-2.065807718, 0.05, None),
    (2.969788662, 3.757, (1.565, 58)),
    (-2.178138596, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),  # 10
    (0.0, 1.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.5268242, 9.775202e-05, -6.257699e-06, 1.353415e-07, -9.694921e-10),
    2: (-0.8177104, -2.20182e-03, -5.079458e-05, 4.552189e-05, -3.61823e-06),
    4: (-21.31511, -2.151681e-02, -2.172492e-02, 2.286686e-02, -1.308899e-02),
    5: (2.973521, -4.795028e-02, 1.66996e-02, -1.561019e-02, 3.849928e-03),
    6: (-0.8719402, 6.206569e-02, -1.408895e-02, -9.870109e-03, 2.23814e-03),
    7: (-2.536702, 1.330541e-02, 1.600899e-03, -1.863735e-03, 1.801866e-04),
    8: (-2.770874, -1.217373e-02, 2.27072e-03, -2.673098e-04, 1.010995e-05),
    9: (-2.41773, -3.383517e-03, 5.625596e-04, -5.679854e-05, 1.080656e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
