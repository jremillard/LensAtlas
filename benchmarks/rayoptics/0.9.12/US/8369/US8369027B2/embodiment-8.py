"""US8369027B2/embodiment-8: miniature camera lens, 5 elements, 3.25 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.25 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.40019, 0.437, (1.544, 55.9)),  # 1
    (-13.7474, 0.007, None),
    (0.0, 0.073, None),  # 3: stop
    (-10.7527, 0.25, (1.634, 23.8)),
    (7.3994, 0.443, None),  # 5
    (-3.1787, 0.282, (1.634, 23.8)),
    (-73.2182, 0.08, None),
    (-4.2654, 0.779, (1.544, 55.9)),
    (-0.60301, 0.123, None),
    (-3.8086, 0.365, (1.544, 55.9)),  # 10
    (0.84933, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.563, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.70629, 2.7054e-01, -5.03314e-01, 3.74442e-01, -2.2361e-01, -9.63234e-01, 8.34005e-01, 8.68585e-01),
    2: (-39.0, -3.79137e-01, 1.06239e+00, -2.3995e+00, 3.03485e+00, -3.22895e+00, 5.59443e+00, -2.61361e+00),
    4: (-59.0, -2.98199e-01, 1.86457e+00, -4.66022e+00, 6.09959e+00, 1.32704e+01, -7.85519e+01, 1.14018e+02),
    5: (33.6333, -7.01875e-02, 2.36102e-01, 1.15465e+00, -6.10284e+00, 3.93347e+00, 1.0544e+01, -9.44151e+00),
    6: (15.365, -4.10122e-01, -4.33309e-01, 3.10406e-01, 1.08105e+00, -2.77856e+00, 2.08785e-01, 0.0),
    7: (50.0, -4.87278e-01, 4.21532e-01, -6.33554e-01, 9.62464e-01, -5.19087e-01, 8.13824e-02, 0.0),
    8: (-49.0, -4.78857e-01, 1.0267e+00, -1.19706e+00, 1.10438e+00, -6.88343e-01, 2.25676e-01, -7.57853e-02),
    9: (-3.13337, -3.43834e-01, 4.8734e-01, -4.17127e-01, 4.12092e-01, -2.25199e-01, 2.70756e-02, 3.92248e-03),
    10: (0.0, 2.36117e-04, 1.56983e-02, 3.19768e-02, -4.59248e-02, 2.91755e-02, -9.79432e-03, 1.31929e-03),
    11: (-8.14347, -1.48647e-01, 1.19926e-01, -7.04255e-02, 2.64255e-02, -5.49264e-03, 4.67668e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
