"""US11774729B2/table-7: wide-angle lens, 9 elements, 1.187 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.187 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.86, 0.56, (1.82, 41)),  # 1
    (4.6, 2.62, None),
    (10.9, 0.54, (1.82, 37)),
    (3.02, 3.3, None),
    (-5.38, 1.51, (1.49, 83)),  # 5
    (5.78, 0.78, None),
    (10.05, 2.07, (1.95, 32)),
    (-10.67, 4.12, None),
    (6.81, 1.76, (1.51, 83)),
    (-6.87, 0.19, None),  # 10
    (0.0, 0.01, None),  # 11: stop
    (10.99, 1.73, (1.5, 82.5)),
    (-2.66, 0.46, (1.846, 23.77)),
    (19.0, 0.17, None),
    (7.2, 1.31, (1.61, 65.7)),  # 15
    (-13.21, 0.09, None),
    (-11.49, 0.84, (1.65, 25)),
    (-4.01, 0.44, None),
    (0.0, 0.21, (1.52, 64)),
    (0.0, 1.86, None),  # 20
    (0.0, 0.4, (1.52, 64)),
    (0.0, 0.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.888e-03, -1.055e-03, 5.734e-04, -4.461e-05),
    18: (-0.135, -2.764e-05, -1.244e-03, 5.021e-04, -3.238e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12, 7: 13, 8: 15, 9: 17}  # number: front surface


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
# From surface 18, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[17:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
