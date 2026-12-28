"""US8441745B2/embodiment-6: wide-angle lens, 4 elements, 1.28 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.28 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.7249, 0.737, (1.544, 55.9)),  # 1
    (14.9498, 0.274, None),
    (0.0, 0.066, None),  # 3: stop
    (-0.90238, 0.396, (1.544, 55.9)),
    (-0.95238, 0.035, None),  # 5
    (1.10503, 0.853, (1.544, 55.9)),
    (-0.4991, 0.126, None),
    (-0.29606, 0.25, (1.633, 23.4)),
    (-0.62653, 0.4, None),
    (0.0, 0.4, (1.516, 64.1)),  # 10
    (0.0, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 3.00257e-01, -2.43782e-01, 1.62434e-01, -4.49697e-02, 0.0, 0.0),
    2: (-90.0, 1.01094e+00, -2.53707e+00, 5.7995e+00, -8.05769e+00, 0.0, 0.0),
    4: (2.55908, 6.13323e-02, -4.10802e+00, 8.62283e+01, -7.58625e+02, 2.47314e+02, 3.19074e-06),
    5: (2.20613, -1.91489e+00, 1.42041e+01, -4.89796e+01, 6.67499e+01, 4.92442e-06, 3.14779e-06),
    6: (-33.0955, 3.62608e-01, -5.71917e-01, 8.15897e-01, -4.32034e-01, 0.0, 0.0),
    7: (-2.88973, -8.01187e-01, 1.56821e+00, -8.25253e-01, 4.17135e-01, 0.0, 0.0),
    8: (-2.00387, 5.5614e-01, -8.7239e-01, 1.07419e+00, -6.48163e-01, 0.0, 0.0),
    9: (-3.56455, 1.08734e+00, -1.30167e+00, 7.6898e-01, -2.16572e-01, 0.0, 0.0),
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
