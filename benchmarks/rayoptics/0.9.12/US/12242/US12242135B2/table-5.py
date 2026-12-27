"""US12242135B2/table-5: camera lens, 6 elements, 10.137 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 10.137 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.934, 2.778, (1.777, 49.6)),  # 1
    (6.96, 3.74, None),
    (26.48, 1.0, (1.884, 41)),
    (5.252, 5.325, None),
    (0.0, 1.111, None),  # 5: stop
    (7.877, 2.067, (1.779, 36.2)),
    (-13.424, 1.226, None),
    (-13.414, 0.515, (1.82, 26.3)),
    (4.445, 2.658, (1.782, 44.7)),
    (-25.639, 1.675, None),  # 10
    (-13.412, 1.306, (1.595, 68.6)),
    (-7.265, 2.722, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.55, None),
    (0.0, 0.4, (1.519, 64.2)),  # 15
    (0.0, 4.526, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -2.00556e-04, 2.75929e-06),
    4: (0.0, 2.00965e-04, -1.34756e-07),
    6: (0.0, 2.80697e-05, 2.12179e-06),
    7: (0.0, 3.86819e-04, -4.9022e-07),
    11: (9.6263, 4.40961e-04, 1.30091e-06),
    12: (1.1922, 1.41768e-03, 2.73979e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11}  # number: front surface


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
