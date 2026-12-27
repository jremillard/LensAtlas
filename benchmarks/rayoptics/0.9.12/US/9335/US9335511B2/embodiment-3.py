"""US9335511B2/embodiment-3: miniature camera lens, 5 elements, 4.16 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.16 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.436, 0.64, (1.544, 56.1)),  # 1: stop
    (6.63, 0.08, None),
    (3.358, 0.27, (1.632, 23.4)),
    (1.706, 0.45, None),
    (13.188, 0.48, (1.544, 56.1)),  # 5
    (-3.79, 0.22, None),
    (-1.061, 0.33, (1.614, 25.6)),
    (-1.207, 0.28, None),
    (4.924, 0.96, (1.544, 56.1)),
    (1.883, 0.17, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.04734, 1.039e-02, 9.817e-03, 1.128e-02, -3.62e-03, 3.154e-03, 1.005e-02),
    2: (0.0, -1.48e-01, 3.499e-01, -4.657e-01, 4.167e-01, -1.825e-01, -9.593e-11),
    3: (0.0, -2.849e-01, 4.791e-01, -5.55e-01, 4.056e-01, -1.943e-01, 7.842e-11),
    4: (1.916, -1.879e-01, 2.221e-01, -1.494e-01, -3.436e-02, 3.671e-02, 5.422e-11),
    5: (0.0, -5.424e-02, 1.372e-02, -1.117e-01, 1.591e-01, -7.781e-02, -6.676e-03),
    6: (0.0, 2.355e-02, 1.825e-02, -9.312e-02, 9.1e-02, -3.215e-02, -2.116e-03),
    7: (-3.555, 3.317e-02, 6.449e-02, -2.497e-02, 1.728e-02, -2.03e-02, 5.935e-03),
    8: (-3.212, -3.105e-02, 5.708e-02, 1.093e-02, -6.751e-03, -3.138e-03, 1.104e-03),
    9: (-17.56, -1.831e-01, 9.539e-02, -3.645e-02, 1.111e-02, -1.95e-03, 1.375e-04),
    10: (-8.176, -7.204e-02, 2.713e-02, -8.822e-03, 1.803e-03, -2.12e-04, 1.069e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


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
# From surface 10, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[9:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
