"""US8730590B1/embodiment-6: miniature camera lens, 4 elements, 2.19 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.19 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.061, 0.581, (1.572, 58)),  # 1
    (2.017, 0.114, None),
    (0.0, 0.187, None),  # 3: stop
    (-4.834, 0.367, (1.572, 58)),
    (-3.88, 0.126, None),  # 5
    (-1.136, 0.498, (1.572, 58)),
    (-1.009, 0.05, None),
    (0.941, 0.489, (1.535, 56.3)),
    (0.825, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.175, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.4696, 2.9798e-01, 5.6312e-02, 2.2565e-02, 2.1895e-01, 9.1497e-02, 0.0, 0.0),
    2: (-3.7219, 1.6205e-01, -1.7049e-01, 2.0773e+00, -1.0781e+01, 1.5518e+01, 0.0, 0.0),
    4: (0.85383, -5.0798e-01, 1.4106e-01, -8.5905e+00, 4.4007e+01, -1.2344e+02, 0.0, 0.0),
    5: (3.0, -6.0171e-02, -1.2535e+00, 1.8543e+00, -1.5774e+00, -1.9845e-01, 0.0, 0.0),
    6: (-16.097, -3.9196e-01, 7.7993e-02, -2.3199e+00, 6.807e+00, -4.5081e+00, 0.0, 0.0),
    7: (-0.053463, -7.5108e-02, -1.944e-01, 5.7091e-01, -4.8568e-01, 4.3017e-01, 0.0, 0.0),
    8: (-6.0677, -3.1835e-03, -9.3058e-01, 1.7955e+00, -1.7219e+00, 9.3013e-01, -2.7054e-01, 3.3074e-02),
    9: (-0.99395, -5.1347e-01, 1.3649e-01, 1.6326e-01, -2.1285e-01, 1.0482e-01, -2.4523e-02, 2.2411e-03),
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
