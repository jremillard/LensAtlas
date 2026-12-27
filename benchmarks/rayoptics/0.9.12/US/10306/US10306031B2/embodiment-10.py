"""US10306031B2/embodiment-10: miniature camera lens, 4 elements, 8.74 mm, f/2.69. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.74 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 3.6, (1.671, 19.3)),  # 1
    (0.0, 1.0, None),
    (0.0, -0.554, None),  # 3: stop
    (2.352, 1.781, (1.545, 56)),
    (-10.054, 0.143, None),  # 5
    (-2.516, 0.413, (1.614, 26)),
    (-57.137, 0.627, None),
    (-29.165, 0.708, (1.614, 26)),
    (-2.126, 0.159, None),
    (-1.097, 0.486, (1.584, 28.2)),  # 10
    (-2.308, 3.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.621, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-0.39316, -1.1424e-04, 1.3064e-03, -2.3475e-03, 9.9706e-04, -2.5634e-04, 0.0, 0.0),
    5: (-3.2086, 2.5652e-02, -2.7173e-02, -8.3734e-03, 1.1764e-02, -3.6468e-03, 3.6854e-04, 0.0),
    6: (-1.0296, 1.9914e-01, -1.6334e-01, 1.0156e-01, -4.6715e-02, 1.4236e-02, -1.8741e-03, 0.0),
    7: (-15.562, 1.6764e-01, -9.8702e-02, 3.015e-02, 3.7768e-02, -4.0687e-02, 1.2412e-02, 0.0),
    8: (-54.527, -5.0563e-02, -7.9576e-03, -6.0433e-02, 7.3603e-02, -5.4545e-02, 1.5557e-02, 0.0),
    9: (1.0532, -3.388e-02, 4.1948e-02, -7.0618e-02, 6.8255e-02, -3.1224e-02, 6.6829e-03, 0.0),
    10: (-0.61421, 1.1074e-01, 3.4923e-02, -1.0518e-01, 1.1345e-01, -6.1173e-02, 1.8628e-02, -2.5584e-03),
    11: (0.13385, 7.922e-02, 4.9329e-03, -4.0352e-02, 3.3454e-02, -1.4847e-02, 3.5135e-03, -3.4406e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10}  # number: front surface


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
