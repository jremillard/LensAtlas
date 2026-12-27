"""US9019635B2/embodiment-2: miniature camera lens, 6 elements, 4.42 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.42 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.296, None),  # 1: stop
    (1.828, 0.682, (1.544, 55.9)),
    (11.042, 0.114, None),
    (9.432, 0.23, (1.65, 21.4)),
    (3.458, 0.479, None),  # 5
    (14.623, 0.408, (1.544, 55.9)),
    (-19.29, 0.33, None),
    (-1.441, 0.27, (1.65, 21.4)),
    (-1.741, 0.118, None),
    (-100.0, 0.729, (1.544, 55.9)),  # 10
    (-1.807, 0.69, None),
    (-2.951, 0.4, (1.535, 55.7)),
    (3.178, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.355, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.20952, -1.974e-04, -4.4258e-03, 1.0538e-02, -1.843e-02, 1.5083e-02, -6.2791e-03),
    3: (-1.0, -5.2544e-02, 5.3292e-02, -1.2911e-02, -3.843e-02, 3.3893e-02, -1.1957e-02),
    4: (-29.364, -1.0477e-01, 1.641e-01, -9.2031e-02, -1.4619e-04, 2.0764e-02, -7.0347e-03),
    5: (-14.072, -2.4055e-02, 1.1529e-01, -6.0798e-02, 1.2681e-02, 5.5946e-03, 8.0573e-04),
    6: (-1.0, -9.933e-02, -2.1195e-02, -9.3678e-03, 1.2324e-02, -1.1956e-02, 6.6005e-03),
    7: (-1.0, -4.4202e-02, -4.6642e-02, 1.4686e-02, -8.8214e-05, -1.9897e-03, 9.5521e-04),
    8: (-0.97575, 1.9692e-01, -1.8048e-01, 1.4345e-01, -7.7632e-02, 2.3447e-02, -3.113e-03),
    9: (-0.89313, 1.1867e-01, -7.2024e-02, 4.346e-02, -2.0276e-02, 4.9303e-03, -4.2118e-04),
    10: (-1.0, -6.2168e-02, 4.4489e-02, -1.8013e-02, 3.1804e-03, -1.0013e-04, -1.7816e-05),
    11: (-2.8777, -2.39e-02, 6.5326e-03, 9.2776e-03, -4.4931e-03, 7.6136e-04, -4.6005e-05),
    12: (-13.972, -3.1933e-02, 8.5086e-03, -9.2289e-04, 1.5571e-05, 5.8806e-06, -3.6988e-07),
    13: (-3.9075, -3.575e-02, 6.9777e-03, -1.0414e-03, 9.5028e-05, -6.2342e-06, 2.1886e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
