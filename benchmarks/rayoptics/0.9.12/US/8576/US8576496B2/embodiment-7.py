"""US8576496B2/embodiment-7: miniature camera lens, 2 elements, 2.71 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.71 / 2.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.036, None),  # 1: stop
    (1.702, 1.039, (1.632, 63.8)),
    (-8.265, 0.598, None),
    (-100.0, 0.893, (1.65, 21.4)),
    (3.071, 0.25, None),  # 5
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.27697, -2.0635e-01, 2.0389e+00, -1.3263e+01, 3.9149e+01, -4.4747e+01, 0.0),
    3: (-30.0, -2.0594e-01, 2.0228e-01, -1.4088e+00, 2.3501e+00, -1.6112e+00, 0.0),
    4: (-1.0, -3.0661e-01, -2.0584e+00, 1.2897e+01, -4.804e+01, 8.6375e+01, -6.6689e+01),
    5: (1.7171, -2.2583e-01, 1.5342e-01, -1.8963e-01, 1.3839e-01, -5.8256e-02, 1.0472e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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
