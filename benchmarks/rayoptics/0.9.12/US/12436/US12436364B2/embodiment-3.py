"""US12436364B2/embodiment-3: telephoto lens, 4 elements, 16.22 mm, f/2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 16.22 / 2.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.072, None),  # 1: stop
    (26.3932, 1.114, (1.523, 58.7)),
    (-10.2954, 0.065, None),
    (3.6678, 0.855, (1.544, 56)),
    (6.3019, 0.04, None),  # 5
    (4.3335, 0.597, (1.614, 25.6)),
    (2.36, 1.094, None),
    (-6.2436, 0.55, (1.544, 56)),
    (-6.5817, 0.59, None),
    (0.0, 0.352, None),  # 10
    (0.0, 12.912, (1.516, 64.1)),
    (0.0, 0.51, None),
    (0.0, 0.21, (1.516, 64.1)),
    (0.0, 1.028, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    2: (2.81894, 2.929214e-04, -2.850258e-04, 3.790171e-06, 2.031667e-06, -6.424625e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (6.57961, -1.031422e-03, 8.76593e-05, 9.36401e-06, -1.140518e-07, 4.492627e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-2.40187, 2.733593e-03, 2.538302e-04, -8.395495e-05, 1.746961e-05, -1.050279e-06, -3.371264e-07, 3.35572e-08, 0.0, 0.0, 0.0),
    5: (-6.47716, 4.996895e-03, 2.566433e-04, 3.714068e-03, -4.094841e-03, 1.955945e-03, -5.410232e-04, 9.256447e-05, -9.693053e-06, 5.710599e-07, -1.45198e-08),
    6: (-2.43617, -4.477443e-03, -2.623532e-03, 6.947904e-03, -6.233023e-03, 2.873408e-03, -7.85028e-04, 1.336801e-04, -1.400453e-05, 8.281264e-07, -2.117086e-08),
    7: (0.0, -1.711391e-02, -6.657428e-03, 6.29155e-03, -5.122007e-03, 2.418542e-03, -6.60152e-04, 1.027515e-04, -8.166246e-06, 2.279725e-07, 0.0),
    8: (0.0, 1.562196e-02, -4.700573e-03, 4.004232e-03, -3.34647e-03, 1.711679e-03, -5.257172e-04, 9.75938e-05, -1.006214e-05, 4.39177e-07, 0.0),
    9: (0.0, 1.255193e-02, -2.464441e-03, 2.577253e-03, -2.197389e-03, 1.209456e-03, -4.05729e-04, 8.234783e-05, -9.334252e-06, 4.51694e-07, 0.0),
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
