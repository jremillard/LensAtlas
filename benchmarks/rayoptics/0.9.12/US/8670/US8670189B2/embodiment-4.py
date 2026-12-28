"""US8670189B2/embodiment-4: miniature camera lens, 4 elements, 2.83 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.83 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.009, None),  # 1: stop
    (1.62388, 0.494, (1.544, 55.9)),
    (-6.2969, 0.446, None),
    (-1.1527, 0.329, (1.65, 21.4)),
    (-4.3207, 0.179, None),  # 5
    (2.01029, 0.57, (1.535, 56.3)),
    (-2.11336, 0.158, None),
    (1.38999, 0.28, (1.535, 56.3)),
    (0.72213, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.10493, -5.08997e-02, -2.83875e-02, -1.51367e+00, 4.64656e+00, -7.50289e+00, 0.0, 0.0),
    3: (-1.0, -2.80419e-01, -8.61338e-02, -1.03989e+00, 3.02268e+00, -3.54204e+00, 0.0, 0.0),
    4: (-0.0343001, -4.20448e-01, 3.6142e-01, 1.7712e+00, 5.08594e-01, -3.94783e+00, -1.71109e+00, 4.79244e+00),
    5: (12.6006, -6.49257e-01, 9.07464e-01, -3.5445e-02, 1.56724e-01, 8.48545e-02, -2.55333e-01, -1.13989e-01),
    6: (-11.3082, -1.22332e-01, 9.82104e-02, -5.31857e-02, -1.7467e-02, 1.07819e-02, 1.0289e-02, -4.60023e-03),
    7: (-20.0, 2.89089e-01, -2.38975e-01, 5.48657e-02, 4.55855e-03, -3.13369e-03, -1.3082e-03, 5.38201e-04),
    8: (-6.79866, -2.43741e-01, 1.42295e-01, -2.3809e-02, -1.61454e-02, -8.91463e-04, 8.80385e-04, 4.43877e-04),
    9: (-3.88762, -2.24582e-01, 1.28049e-01, -4.93485e-02, 5.3087e-03, 1.4391e-03, -9.34772e-04, 1.78029e-04),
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
