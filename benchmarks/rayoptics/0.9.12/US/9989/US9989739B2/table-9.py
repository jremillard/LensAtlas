"""US9989739B2/table-9: camera lens, 7 elements, 4.199 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.199 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.61792683, 2.411, (1.497, 81.61)),  # 1
    (12.68763338, 7.462, None),
    (-486.8597876, 2.495, (1.497, 81.61)),
    (9.631135274, 7.111, None),
    (-15.1878868, 18.027, (1.565, 58)),  # 5
    (-9.777714777, 1.381, None),
    (0.0, -1.331, None),  # 7: stop
    (9.563515517, 8.313, (1.54, 59.46)),
    (-22.12382624, 0.05, None),
    (-329.152625, 1.632, (1.65, 21.4)),  # 10
    (6.548784505, 2.119, None),
    (10.75216906, 5.096, (1.497, 81.61)),
    (-9.193231417, 0.05, None),
    (77.87326652, 3.055, (1.65, 21.4)),
    (26.23557253, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.827, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-3.093362, -2.174621e-04, -5.693067e-07, -1.052689e-08, -2.723416e-12),
    6: (-2.411631, -1.293193e-04, 5.233277e-07, -2.283205e-09, 3.996551e-12),
    10: (50.0, -6.797432e-05, -1.952709e-05, 5.436297e-07, -6.508666e-09),
    11: (-0.6207054, -1.054489e-04, -2.091586e-05, 7.74743e-07, -7.281772e-09),
    14: (48.8603, -1.343012e-03, -1.323314e-05, -5.764588e-07, 1.421125e-08),
    15: (14.39181, -1.188189e-03, -4.816357e-05, 1.661783e-06, -1.829514e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
