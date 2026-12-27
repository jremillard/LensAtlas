"""US8736986B2/embodiment-9: miniature camera lens, 2 elements, 2.52 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.52 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.052, None),  # 1: stop
    (1.519, 1.13, (1.542, 62.9)),
    (-3.813, 0.208, None),
    (0.0, 0.25, None),
    (5.621, 0.785, (1.583, 30.2)),  # 5
    (1.324, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.1073, -2.4062e-01, 3.4263e+00, -2.0961e+01, 5.3883e+01, -4.4781e+01, 0.0),
    3: (29.693, -3.3346e-01, 7.715e-01, -2.5063e+00, 3.5133e+00, -1.1763e+00, 0.0),
    5: (-21.781, -7.5129e-01, -7.5961e-01, 8.3546e+00, -4.3666e+01, 9.751e+01, -8.9778e+01),
    6: (-6.9281, -2.068e-01, 1.9378e-01, -2.026e-01, 1.3602e-01, -5.2423e-02, 8.5947e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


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
