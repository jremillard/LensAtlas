"""US8441745B2/embodiment-2: miniature camera lens, 4 elements, 1.29 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.29 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.3993, 1.047, (1.544, 55.9)),  # 1
    (-6.4928, 0.475, None),
    (0.0, 0.074, None),  # 3: stop
    (-0.81327, 0.386, (1.544, 55.9)),
    (-0.84827, 0.025, None),  # 5
    (1.19942, 0.902, (1.544, 55.9)),
    (-0.4946, 0.111, None),
    (-0.29934, 0.272, (1.634, 23.8)),
    (-0.68456, 0.4, None),
    (0.0, 0.4, (1.516, 64.1)),  # 10
    (0.0, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.48524e-01, -7.19081e-02, 2.36915e-02, -3.56692e-03, 0.0, 0.0),
    2: (-21.2154, 4.04e-01, -6.06725e-01, 4.98249e-01, -2.15125e-01, 0.0, 0.0),
    4: (1.62956, 2.75495e-01, -6.93434e+00, 1.13701e+02, -6.49132e+02, -4.69659e-08, -3.45169e-08),
    5: (1.23795, -7.692e-01, 4.00938e+00, -5.50363e-01, -1.07179e+01, -5.76446e-08, -3.5573e-08),
    6: (-24.9291, 3.42038e-01, -4.62094e-01, 6.33057e-01, -2.87204e-01, 0.0, 0.0),
    7: (-3.24218, -8.78871e-01, 1.61465e+00, -1.59886e+00, 1.6737e+00, 0.0, 0.0),
    8: (-2.17596, 3.94783e-01, -1.03749e+00, 1.60349e+00, -4.79334e-01, 0.0, 0.0),
    9: (-4.28093, 1.04708e+00, -1.37697e+00, 9.88754e-01, -2.98073e-01, 0.0, 0.0),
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
