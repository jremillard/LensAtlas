"""US8717687B2/embodiment-2: miniature camera lens, 5 elements, 2.8 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.8 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.146, None),  # 1: stop
    (1.90474, 0.49, (1.544, 55.9)),
    (-50.9961, 0.19, None),
    (11.5161, 0.223, (1.65, 21.4)),
    (2.43482, 0.234, None),  # 5
    (3.3445, 0.458, (1.544, 55.9)),
    (17.5114, 0.338, None),
    (-4.8229, 0.547, (1.544, 55.9)),
    (-0.74563, -0.3, None),
    (0.0, 0.35, None),  # 10
    (42.673, 0.558, (1.544, 55.9)),
    (0.79039, 0.55, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.648797, -3.91461e-02, 1.33926e-01, -4.85946e-01, 6.18354e-01, -3.2539e-01, -1.03504e-01, 8.36403e-04),
    3: (-1.0, -3.59083e-02, -1.06861e-01, 1.69335e-01, -5.50948e-01, 7.46213e-01, -8.59983e-01, 4.67095e-01),
    4: (10.0, -2.25174e-01, 1.67527e-01, -4.73179e-01, 8.75943e-01, -1.43541e+00, 9.04493e-01, 4.48419e-03),
    5: (-7.69868, -1.68709e-01, 2.22579e-01, -3.32477e-01, 2.03061e-01, -4.51618e-02, -4.87941e-02, 3.41957e-02),
    6: (-90.0, 1.04847e-01, -2.77195e-01, 2.07926e-01, -2.25545e-02, -8.58331e-02, -1.26123e-02, 3.33001e-02),
    7: (-1.0, -2.02865e-01, 4.5588e-01, -7.91893e-01, 5.20028e-01, -4.24511e-03, -1.95121e-01, 8.0654e-02),
    8: (0.827199, -3.04917e-01, 5.93518e-01, -5.2485e-01, 2.02257e-01, -3.93834e-02, -1.35937e-02, 7.51448e-03),
    9: (-3.54748, -2.13264e-01, 2.3432e-01, -2.76726e-02, -3.82926e-02, 6.53974e-03, 5.03825e-04, 8.14022e-04),
    11: (-1.0, 2.91291e-02, -8.27293e-02, 4.83554e-02, -1.3779e-02, 3.27834e-03, -9.81351e-04, 1.4303e-04),
    12: (-4.95114, -6.55143e-02, 2.72166e-02, -9.92094e-03, 2.23507e-03, -3.06454e-04, 1.65711e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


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
