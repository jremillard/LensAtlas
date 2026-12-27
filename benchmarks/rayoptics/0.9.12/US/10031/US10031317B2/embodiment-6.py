"""US10031317B2/embodiment-6: miniature camera lens, 3 elements, 3.74 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.74 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.019, 0.897, (1.544, 55.9)),  # 1
    (-29.138, 0.043, None),
    (0.0, 0.04, None),  # 3: stop
    (-21.304, 0.398, (1.65, 21.4)),
    (1.942, 0.386, None),  # 5
    (-1.327, 0.913, (1.65, 21.5)),
    (-1.878, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.664, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.84746, 6.0185e-02, 2.318e-01, -7.1377e-01, 1.2625e+00, -8.3928e-01, 0.0),
    2: (89.755, -4.0702e-02, 1.9275e-02, -2.0031e-01, -1.1922e+00, 2.3049e+00, 0.0),
    4: (29.088, -3.5025e-02, 1.8905e-02, 1.639e-01, -2.7786e+00, 5.039e+00, 0.0),
    5: (-90.0, 1.8765e+00, -1.6625e+01, 1.2879e+02, -5.5827e+02, 1.2666e+03, -1.0836e+03),
    6: (2.0093, -1.6625e-01, -5.7407e-01, 3.3326e+00, -1.1696e+01, 1.8123e+01, 2.3398e+01),
    7: (-0.9333, -5.271e-02, -2.7752e-01, 8.3666e-01, -1.4095e+00, 1.1764e+00, -3.8722e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
