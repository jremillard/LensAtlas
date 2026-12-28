"""US11774729B2/table-1: wide-angle lens, 9 elements, 1.217 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.217 / 1.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.01, 0.56, (1.89, 41)),  # 1
    (4.86, 2.62, None),
    (11.69, 0.46, (1.89, 41)),
    (3.12, 3.26, None),
    (-4.71, 1.61, (1.5, 83)),  # 5
    (5.51, 0.78, None),
    (10.08, 2.07, (1.96, 32)),
    (-10.65, 3.65, None),
    (6.62, 2.38, (1.5, 83)),
    (-6.97, 0.18, None),  # 10
    (0.0, 0.01, None),  # 11: stop
    (11.34, 1.72, (1.5, 83)),
    (-2.66, 0.4, (1.846, 23.77)),
    (20.13, 0.12, None),
    (7.35, 1.29, (1.6, 68)),  # 15
    (-13.04, 0.09, None),
    (-11.95, 0.83, (1.64, 25)),
    (-4.01, 0.63, None),
    (0.0, 0.21, (1.52, 64)),
    (0.0, 1.88, None),  # 20
    (0.0, 0.4, (1.52, 64)),
    (0.0, 0.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.825e-03, -1.053e-03, 5.725e-04, -4.367e-05),
    18: (-0.127, -3.311e-05, -1.245e-03, 4.998e-04, -3.294e-05),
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
