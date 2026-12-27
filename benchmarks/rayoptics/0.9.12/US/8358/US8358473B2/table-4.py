"""US8358473B2/table-4: miniature camera lens, 4 elements, 3.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.9 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.25263, 0.545, (1.544, 55.9)),  # 1
    (-802.4386, 0.04, None),
    (0.0, 0.009, None),  # 3: stop
    (3.5812, 0.244, (1.634, 23.8)),
    (1.29149, 0.912, None),  # 5
    (-1.17849, 0.474, (1.544, 55.9)),
    (-1.18598, 0.208, None),
    (2.26239, 0.822, (1.535, 56.3)),
    (2.05288, 0.7, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.353, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.11263, 1.40822e-02, 4.63013e-02, -5.44994e-02, 1.24001e-01, 0.0, 0.0),
    2: (-90.0, 1.1598e-01, -1.90874e-01, 4.08106e-01, -4.23253e-01, 0.0, 0.0),
    4: (-47.4807, 8.98965e-02, -3.59422e-01, 6.43161e-01, -8.33351e-01, 0.0, 0.0),
    5: (1.35881, -1.52792e-01, 4.4504e-02, -1.1816e-01, 1.02575e-01, -3.12074e-01, 0.0),
    6: (-4.99634, -4.18192e-01, 8.2473e-02, -1.43683e-01, 1.85547e-01, 1.19482e-01, 0.0),
    7: (-0.02, -2.05978e-01, 2.81896e-01, -3.08773e-01, 1.94282e-01, 0.0, 0.0),
    8: (-21.2128, -1.19587e-01, 7.94066e-02, -2.30659e-02, 9.42736e-04, 7.87833e-04, -1.07245e-04),
    9: (-1.38235, -1.71564e-01, 6.79844e-02, -2.39703e-02, 6.05816e-03, -1.00568e-03, 7.74255e-05),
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
