"""US8611023B2/embodiment-2: miniature camera lens, 5 elements, 3.52 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.52 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.163, None),  # 1: stop
    (1.62566, 0.636, (1.544, 55.9)),
    (23.1214, 0.157, None),
    (33.8856, 0.331, (1.64, 23.3)),
    (2.30205, 0.141, None),  # 5
    (2.11075, 0.285, (1.544, 55.9)),
    (2.2813, 0.141, None),
    (5.6486, 1.372, (1.535, 56.3)),
    (-0.83938, 0.177, None),
    (-3.8331, 0.3, (1.535, 56.3)),  # 10
    (0.89464, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.10592, 2.1514e-01, -1.79989e-01, 1.9304e-01, -1.2989e-01, 3.41999e-02, -2.42747e-02),
    3: (-1.0, -2.2319e-02, -2.82278e-02, -9.22139e-02, 5.23149e-02, -8.40781e-02, 1.78025e-03),
    4: (-20.0, -1.07172e-01, -7.66487e-02, 1.76192e-01, -6.90089e-01, 8.26466e-01, -3.89762e-01),
    5: (-7.93898, -4.31192e-02, -1.67402e-02, 1.63943e-01, -4.50011e-01, 4.35152e-01, -1.45067e-01),
    6: (-0.217779, -1.90672e-01, -4.34381e-02, 2.82914e-01, -4.0288e-01, 1.9978e-01, -2.05908e-02),
    7: (-0.962428, -1.30866e-01, -7.42532e-02, 1.26526e-01, -6.58647e-02, 4.18254e-02, -1.02045e-02),
    8: (-1.0, -1.51088e-02, 3.07202e-02, -2.14144e-01, 3.10583e-01, -1.68513e-01, 3.23821e-02),
    9: (-4.84193, -1.03449e-01, 1.22672e-01, -1.2467e-01, 6.75383e-02, -1.6749e-02, 1.34082e-03),
    10: (2.67056, -8.6064e-02, -4.70149e-02, 3.17395e-02, -1.02564e-02, -1.79212e-03, 1.42931e-03),
    11: (-7.49164, -1.06739e-01, 3.93416e-02, -1.31631e-02, 2.10242e-03, -1.28308e-04, 7.91903e-06),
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
