"""US10203486B2/embodiment-3: miniature camera lens, 6 elements, 3.999 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.999 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.547263087, 1.067, (1.544, 55.96)),  # 1
    (2.662712721, 3.893, None),
    (-28.88634478, 4.332, (1.643, 22.47)),
    (-24.30929472, 0.533, None),
    (-24.82158481, 2.816, (1.544, 55.96)),  # 5
    (-5.833576339, 0.533, None),
    (0.0, 0.533, None),  # 7: stop
    (7.558437175, 3.124, (1.544, 55.96)),
    (-5.964333797, 0.533, None),
    (-13.71086686, 1.067, (1.643, 22.47)),  # 10
    (3.896060474, 0.603, None),
    (5.578045133, 3.637, (1.544, 55.96)),
    (-10.9782076, 1.861, None),
    (0.0, 1.067, (1.517, 64.13)),
    (0.0, 1.069, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-19.41404, -6.045865e-04, 5.2187e-06, 2.770496e-09, 0.0),
    2: (-0.5281141, -2.48619e-03, 1.741766e-04, -7.297705e-06, 0.0),
    3: (37.95835, -6.471595e-07, 4.318362e-06, 1.35496e-06, 6.203072e-09),
    4: (-33.51217, 9.952926e-04, 7.604463e-05, 3.6015e-06, -4.824916e-07),
    5: (2.29389, 1.661026e-03, 6.912698e-05, -6.164648e-06, -1.157494e-07),
    6: (-0.04662394, 3.015079e-04, 2.979464e-06, -1.598236e-06, 3.395097e-08),
    8: (1.323445, -1.137148e-03, -4.767317e-05, 4.052777e-06, -9.104622e-07),
    9: (-2.651127, -5.955102e-04, -1.309752e-04, 3.935948e-06, -2.472345e-07),
    10: (-71.19537, -8.873309e-03, 5.234795e-04, -4.2993e-05, 2.247266e-06),
    11: (-0.1131008, -7.920514e-03, 1.757302e-04, -1.414302e-05, 5.939014e-08),
    12: (0.3448095, 1.533477e-04, -2.064479e-05, 1.590306e-06, -2.867026e-08),
    13: (-7.545347, -4.069689e-04, 1.725698e-04, 2.925971e-06, 6.673761e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
