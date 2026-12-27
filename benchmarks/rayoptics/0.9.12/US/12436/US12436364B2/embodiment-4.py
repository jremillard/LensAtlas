"""US12436364B2/embodiment-4: telephoto lens, 4 elements, 15.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 15.8 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.425, None),  # 1: stop
    (9.2911, 1.036, (1.589, 61.3)),
    (-185.3292, 0.065, None),
    (3.8039, 0.905, (1.545, 56.1)),
    (6.3689, 0.04, None),  # 5
    (4.6557, 0.681, (1.614, 25.6)),
    (2.4677, 0.713, None),
    (21.9355, 0.44, (1.669, 19.5)),
    (25.2474, 0.59, None),
    (0.0, 0.353, None),  # 10
    (0.0, 12.912, (1.516, 64.1)),
    (0.0, 0.51, None),
    (0.0, 0.21, (1.516, 64.1)),
    (0.0, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    4: (-1.45398, 1.810644e-03, 1.212651e-03, -4.601436e-04, 1.63494e-04, -3.459215e-05, 3.844347e-06, -1.90739e-07, 0.0, 0.0, 0.0),
    5: (-9.02712, -1.075145e-02, 2.242584e-02, -2.440501e-02, 1.773889e-02, -8.230337e-03, 2.451625e-03, -4.665397e-04, 5.469417e-05, -3.593288e-06, 1.011619e-07),
    6: (-1.58505, -6.949752e-03, 1.296376e-02, -2.061643e-02, 1.717249e-02, -8.572655e-03, 2.702224e-03, -5.405294e-04, 6.643711e-05, -4.575011e-06, 1.352198e-07),
    7: (0.0, 1.526405e-02, -1.562696e-02, 2.55594e-03, 3.130491e-03, -3.374747e-03, 1.597692e-03, -4.04192e-04, 5.276894e-05, -2.793654e-06, 0.0),
    8: (0.0, 3.345912e-02, -1.760081e-02, 9.144587e-03, -3.314768e-03, 5.418522e-06, 5.373366e-04, -2.116074e-04, 3.489355e-05, -2.213646e-06, 0.0),
    9: (0.0, 2.384946e-02, -1.43453e-02, 1.042624e-02, -6.452479e-03, 2.56559e-03, -5.848502e-04, 6.377914e-05, -9.635419e-07, -2.734476e-07, 0.0),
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
