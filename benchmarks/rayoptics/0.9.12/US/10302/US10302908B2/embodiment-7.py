"""US10302908B2/embodiment-7: miniature camera lens, 6 elements, 3.305 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.305 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.74016, 0.3, (1.48749, 70.45)),  # 1
    (1.58421, 0.758298, None),
    (2.93118, 0.596215, (1.65, 21.4)),
    (3.88041, 0.338622, None),
    (0.0, 0.4, None),  # 5: stop
    (37.19416, 1.596196, (1.565, 58)),
    (-1.75851, 0.05, None),
    (-1.71372, 0.3, (1.65, 21.4)),
    (-3.22275, 0.05, None),
    (-15.9959, 1.692983, (1.565, 58)),  # 10
    (-2.47812, 3.080278, None),
    (-5.10993, 0.537409, (1.65, 21.4)),
    (-25.2301, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, -0.00453, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.261434, 2.23578e-02, 4.41321e-03, -2.42884e-03, 2.09726e-03),
    4: (14.321146, 3.9378e-02, -5.11123e-03, 6.97801e-03, -1.04622e-03),
    6: (50.0, 3.81084e-03, 5.26948e-03, 1.86455e-04, -9.27648e-04),
    7: (-0.054048, -9.16627e-03, 1.89108e-03, 5.88858e-04, 5.19168e-04),
    8: (-0.305679, -8.03831e-03, 6.92978e-04, 8.67368e-04, 4.81945e-04),
    9: (-1.141414, 7.04405e-03, 1.87945e-04, 2.19901e-04, -5.79582e-06),
    10: (-50.0, 3.77482e-03, 6.53841e-04, -2.00729e-05, -2.33137e-06),
    11: (-0.658394, 1.73384e-03, 2.74758e-04, 5.10262e-06, 1.51492e-05),
    12: (1.219597, -3.35769e-03, -3.42151e-04, -3.68568e-05, -4.20823e-06),
    13: (50.0, -2.36695e-03, -3.78363e-04, -7.03267e-06, 3.66849e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
