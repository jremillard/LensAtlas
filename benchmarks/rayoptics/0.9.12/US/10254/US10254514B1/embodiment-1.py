"""US10254514B1/embodiment-1: miniature camera lens, 7 elements, 3.799 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.799 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # 1: stop
    (42.3291, 0.2, (1.6713, 19.24)),
    (15.8764, 0.02, None),
    (2.5272, 0.43, (1.5445, 55.99)),
    (-12.5547, 0.03, None),  # 5
    (3.3353, 0.205, (1.6713, 19.24)),
    (2.7323, 0.598, None),
    (19.5636, 0.381, (1.9459, 17.98)),
    (7.0939, 0.322, None),
    (-3.3231, 0.962, (1.5352, 56.09)),  # 10
    (-0.8589, 0.02, None),
    (-102.1416, 0.205, (1.5352, 56.09)),
    (3.8475, 0.134, None),
    (2.6759, 0.626, (1.7292, 54.67)),
    (1.0866, 0.719, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (99.043, -7.4116e-02, -1.6863e-02, 8.0719e-02, -4.1698e-02, -5.993e-02, 7.0098e-02, -2.2164e-02),
    3: (-66.301, -1.1545e-01, 3.1376e-02, 1.6776e-01, -2.6283e-01, 4.1942e-02, 1.457e-01, -8.5612e-02),
    4: (-11.01, 4.1628e-02, -3.5804e-02, 1.1136e-01, -1.4999e-01, -5.3721e-02, 1.6964e-01, -1.0788e-01),
    5: (99.117, 7.6563e-03, -8.891e-02, 9.0156e-02, -1.7364e-02, -1.0565e-01, 5.3753e-02, -3.9155e-03),
    6: (0.0, -4.9922e-02, 1.4262e-02, -3.0698e-03, -5.0994e-02, 3.0707e-02, -3.6543e-02, 2.8502e-02),
    7: (0.0, -7.2152e-02, 6.4451e-02, -1.0223e-01, 1.5008e-02, 3.5092e-02, -6.6073e-02, 3.2268e-02),
    8: (-60.107, -1.3972e-01, -1.1572e-02, -2.1076e-02, 2.577e-02, 1.1087e-02, -3.5737e-02, 1.1023e-02),
    9: (2.8916, -1.0448e-01, 2.2746e-03, 3.2006e-03, 1.1318e-03, 1.6621e-03, -1.5146e-03, 4.0991e-04),
    10: (1.5353, 1.3586e-02, 2.1419e-02, -9.7779e-03, 1.2717e-05, 1.4106e-03, 3.8779e-04, -3.4212e-04),
    11: (-2.867, -8.0492e-02, 3.3467e-02, -4.2973e-04, -3.3988e-04, -6.3384e-05, -8.1156e-06, -3.8144e-06),
    12: (-82.181, 4.416e-03, -1.1251e-03, -1.5269e-04, -1.8485e-04, 2.9494e-05, 7.1553e-06, -8.5975e-07),
    13: (-49.859, -1.2764e-02, -3.1925e-04, -9.0938e-05, -5.8753e-07, 2.2522e-06, 3.1317e-07, 5.0138e-08),
    14: (-11.96, -2.4093e-02, -3.2842e-04, 1.4523e-04, 2.2305e-05, 1.2839e-06, -1.6988e-07, -8.0091e-08),
    15: (-6.0214, -2.4168e-02, 3.4516e-03, -4.5897e-04, 4.1937e-05, -2.2749e-06, -1.2523e-08, 8.7884e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
