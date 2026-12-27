"""US8878975B2/embodiment-10: miniature camera lens, 4 elements, 2.29 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.29 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.053, None),  # 1: stop
    (1.31523, 0.424, (1.544, 55.9)),
    (-35.7143, 0.189, None),
    (-8.0645, 0.353, (1.64, 23.3)),
    (4.4431, 0.16, None),  # 5
    (-2.28355, 0.533, (1.535, 56.3)),
    (-0.52303, 0.03, None),
    (3.7738, 0.38, (1.535, 56.3)),
    (0.53579, 0.5, None),
    (0.0, 0.15, (1.517, 64.2)),  # 10
    (0.0, 0.358, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.77933, -3.07601e-02, -2.40251e-01, -3.98509e-01, -2.80753e+00, 0.0, 0.0, 0.0),
    3: (1.0, -5.25746e-01, -7.56583e-01, 7.31066e-01, -6.09348e-01, 0.0, 0.0, 0.0),
    4: (-20.0, -7.67155e-01, 2.78844e-02, -4.71066e+00, 2.80583e+01, -3.14936e+01, 0.0, 0.0),
    5: (1.0, -1.97613e-01, 2.08185e-01, -9.69476e-01, 2.05625e+00, 0.0, 0.0, 0.0),
    6: (-1.85524, 2.50881e-01, 7.97272e-02, 3.11408e+00, -2.21498e+01, 5.68342e+01, -7.10715e+01, 3.64912e+01),
    7: (-3.24063, -2.34756e-01, 1.68561e-01, 1.85265e+00, -2.72228e+00, -7.03691e-01, 3.52079e+00, -1.79025e+00),
    8: (-20.0, -3.78338e-01, 5.30853e-01, -6.10509e-01, 4.12563e-01, -1.86642e-01, 1.12849e-01, -4.14538e-02),
    9: (-5.24407, -3.61337e-01, 6.11547e-01, -7.99002e-01, 6.69024e-01, -3.42737e-01, 9.68654e-02, -1.14766e-02),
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
