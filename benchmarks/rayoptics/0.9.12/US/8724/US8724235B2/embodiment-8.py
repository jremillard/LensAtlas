"""US8724235B2/embodiment-8: miniature camera lens, 3 elements, 1.97 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.97 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.0765, 0.483, (1.592, 68.4)),  # 1
    (-0.93619, -0.088, None),
    (0.0, 0.535, None),  # 3: stop
    (-0.51215, 0.266, (1.65, 21.4)),
    (-0.73577, 0.204, None),  # 5
    (1.37924, 0.522, (1.535, 56.3)),
    (1.12367, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-50.0, -6.29338e-01, -1.74102e+00, 4.47625e+00, -2.15851e+01, 2.02833e+01, -1.3319e+02, 3.62824e+01),
    2: (-2.26489, -7.33187e-01, 5.13049e-01, -3.06455e+00, 5.77398e+00, -4.31752e-03, -1.46215e-02, -1.29645e-02),
    4: (-3.93487, -1.31302e+00, 6.73662e+00, 2.6529e+01, -1.69257e+02, 2.33924e+02, -4.51995e-03, -7.38459e-02),
    5: (-2.21794, -3.73824e-02, -3.44497e-02, 9.25542e+00, 2.53323e+01, -1.74577e+02, 2.4234e+02, -7.57803e+01),
    6: (-4.08124, -9.73808e-01, 1.07319e+00, -6.84187e-01, 4.72371e-01, -8.99275e-02, -2.82926e-01, -5.7098e-01),
    7: (-3.78484, -5.20099e-01, 4.87534e-01, -2.76689e-01, 2.15738e-02, 3.95629e-02, 2.64706e-03, -1.57071e-02),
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
