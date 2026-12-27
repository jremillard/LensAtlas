"""US10185128B2/embodiment-1: miniature camera lens, 5 elements, 3.12 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.12 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.174, None),  # 1: stop
    (1.278, 0.436, (1.545, 56)),
    (4.428, 0.035, None),
    (8.614, 0.21, (1.614, 26)),
    (4.249, 0.333, None),  # 5
    (5.963, 0.21, (1.66, 20.4)),
    (3.257, 0.226, None),
    (-3.156, 0.885, (1.544, 55.9)),
    (-0.51, 0.03, None),
    (11.182, 0.3, (1.534, 55.9)),  # 10
    (0.526, 0.393, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.847, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.1696, 1.936e-01, 1.5523e-01, -2.0016e+00, 6.0478e+00, -9.9174e+00, 5.6697e+00, 0.0),
    3: (9.6813, -5.3045e-01, 4.3082e-01, 1.8884e+00, -8.1201e+00, 1.0516e+01, -4.6121e+00, 0.0),
    4: (90.0, -4.6698e-01, 1.2737e+00, 6.719e-01, -7.1892e+00, 1.1653e+01, -5.7164e+00, 0.0),
    5: (30.627, -1.0633e-01, 9.3187e-01, -5.4389e-01, -2.9346e+00, 7.4853e+00, -5.6828e+00, 0.0),
    6: (-42.381, -4.5346e-01, -1.6601e-01, 3.0342e+00, -1.2073e+01, 2.0472e+01, -1.3595e+01, 0.0),
    7: (-22.054, -3.3977e-01, 8.1286e-02, 8.0307e-01, -2.6251e+00, 3.9398e+00, -2.8473e+00, 7.8311e-01),
    8: (-31.417, -2.987e-01, 4.9234e-01, -1.7928e+00, 3.6154e+00, -3.3049e+00, 1.4109e+00, -2.3405e-01),
    9: (-4.1832, -4.0313e-01, 2.6818e-01, 2.3022e-01, -1.0337e+00, 1.1615e+00, -5.2811e-01, 8.5364e-02),
    10: (-99.0, -2.1101e-01, 8.7462e-02, -2.1715e-03, -7.2003e-03, 2.1446e-03, -2.6151e-04, 1.2022e-05),
    11: (-6.5158, -1.674e-01, 1.0539e-01, -5.1424e-02, 1.6135e-02, -3.0016e-03, 3.0272e-04, -1.2793e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
