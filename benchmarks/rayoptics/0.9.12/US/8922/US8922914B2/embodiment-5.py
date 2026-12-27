"""US8922914B2/embodiment-5: miniature camera lens, 4 elements, 2 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.041, None),  # 1: stop
    (1.565, 0.477, (1.544, 55.9)),
    (-3.18, 0.17, None),
    (-7.308, 0.28, (1.634, 23.8)),
    (3.648, 0.142, None),  # 5
    (-1.291, 0.542, (1.544, 55.9)),
    (-0.408, 0.05, None),
    (-50.0, 0.372, (1.544, 55.9)),
    (0.54, 0.45, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.76502, -1.1794e-01, -7.5448e-01, 1.9908e+00, -9.2872e+00, 6.3709e-01, -4.1868e-01, 0.0),
    3: (-9.833, -7.2144e-01, -2.4271e-01, -5.6462e-01, 2.8312e+00, -1.8205e+00, -7.199e+00, 0.0),
    4: (-0.29563, -1.009e+00, -1.1457e+00, -1.5911e+00, 2.4782e+01, -2.5373e+01, 0.0, 0.0),
    5: (-1.0, -3.4592e-01, 8.34e-01, -2.3188e+00, -2.8805e+00, 9.2674e+00, 0.0, 0.0),
    6: (0.1751, 1.2847e-01, 5.1117e-01, 1.9915e+01, -1.1262e+02, 2.4908e+02, -2.4838e+02, 9.3011e+01),
    7: (-3.0798, -9.6377e-01, 2.677e+00, -3.5915e+00, 2.1394e+00, 9.003e+00, -1.4722e+01, 5.4937e+00),
    8: (-1.0, 2.0736e-01, -6.9578e-01, 8.5847e-01, -5.8299e-01, -4.0628e-02, 3.5286e-01, -1.4678e-01),
    9: (-7.4198, -2.6022e-01, 4.1459e-01, -6.4646e-01, 6.1971e-01, -3.6705e-01, 1.1884e-01, -1.565e-02),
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
