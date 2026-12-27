"""US10031317B2/embodiment-12: miniature camera lens, 3 elements, 3.83 mm, f/2.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.83 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.325, None),  # 1: stop
    (0.916, 0.551, (1.53, 55.8)),
    (28.331, 0.08, None),
    (3.64, 0.313, (1.64, 23.3)),
    (0.938, 0.633, None),  # 5
    (-1.494, 0.527, (1.64, 23.3)),
    (-1.524, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.244, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.66938, 9.4013e-02, 3.2108e-01, -8.8168e-01, 1.9267e+00, -9.7768e-01, 0.0),
    3: (90.0, -4.105e-02, 2.5273e-02, 4.9037e-02, 1.5435e+00, -3.5313e+00, 0.0),
    4: (-69.099, -1.3234e-01, -1.4519e-01, 4.415e-01, 1.8095e+00, -6.8589e+00, 0.0),
    5: (-20.744, 2.8377e+00, -2.1851e+01, 1.4515e+02, -5.7798e+02, 1.2667e+03, -1.0836e+03),
    6: (2.3276, -1.6915e-01, -6.2761e-01, 3.0321e+00, -9.2903e+00, 5.9049e+00, 1.4239e+01),
    7: (-0.07781, -8.564e-02, -2.6569e-01, 7.386e-01, -1.485e+00, 1.2989e+00, -4.4284e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
