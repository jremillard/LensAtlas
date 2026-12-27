"""US8611023B2/embodiment-8: miniature camera lens, 5 elements, 3.57 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.57 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.019, None),  # 1: stop
    (1.9432, 0.722, (1.544, 55.9)),
    (-3.9492, 0.184, None),
    (-4.5042, 0.252, (1.634, 23.8)),
    (3.5909, 0.226, None),  # 5
    (4.0842, 0.327, (1.634, 23.8)),
    (5.3211, 0.178, None),
    (15.7431, 1.025, (1.544, 55.9)),
    (-1.16806, 0.376, None),
    (-4.1392, 0.25, (1.544, 55.9)),  # 10
    (1.2467, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-11.3818, 1.62988e-01, -2.38766e-01, 2.06743e-01, -1.83317e-01, 3.40938e-02, -2.44535e-02),
    3: (-12.1641, -6.8714e-02, -8.33633e-02, -1.66245e-02, 9.1959e-02, -8.40824e-02, 1.76471e-03),
    4: (-15.7754, -5.43625e-02, -1.26313e-01, 3.56195e-01, -6.81674e-01, 8.26486e-01, -3.89736e-01),
    5: (-12.6285, -5.87522e-02, -4.13272e-02, 1.6907e-01, -4.41673e-01, 3.99915e-01, -1.45061e-01),
    6: (-10.8923, -1.80284e-01, -1.10921e-01, 2.92292e-01, -3.95361e-01, 1.73856e-01, -1.15705e-03),
    7: (-1.0, -1.56715e-01, -7.21079e-02, 1.28745e-01, -6.22381e-02, 4.7828e-02, -9.05141e-03),
    8: (-1.0, -1.80764e-02, 4.65272e-02, -2.161e-01, 3.00532e-01, -1.72749e-01, 3.59827e-02),
    9: (-5.41695, -5.10474e-02, 1.28789e-01, -1.30904e-01, 6.61271e-02, -1.66789e-02, 1.28276e-03),
    10: (2.75868, -5.89023e-02, -3.80438e-02, 3.42089e-02, -9.97886e-03, -2.47282e-03, 1.04258e-03),
    11: (-7.30254, -1.05143e-01, 3.67693e-02, -1.12748e-02, 1.90107e-03, -2.65897e-04, 3.17118e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
