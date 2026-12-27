"""US10895718B2/embodiment-7: wide-angle lens, 7 elements, 4.34 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 4.34 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.606, 0.28, (1.545, 56.1)),  # 1
    (-4.454, 0.319, None),
    (0.0, -0.289, None),
    (2.015, 0.513, (1.544, 56)),
    (3.55, 0.141, None),  # 5
    (0.0, 0.364, None),  # 6: stop
    (109.282, 0.707, (1.545, 56.1)),
    (-2.569, -0.388, None),
    (0.0, 0.419, None),
    (185.927, 0.35, (1.669, 19.4)),  # 10
    (6.118, 0.646, None),
    (-3.812, 0.356, (1.669, 19.4)),
    (-6.657, 0.098, None),
    (-3.718, 0.929, (1.544, 56)),
    (-1.058, 0.198, None),  # 15
    (7.44, 0.609, (1.534, 55.9)),
    (1.087, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-24.996, 4.3999e-02, -1.7824e-02, 1.2929e-02, -5.283e-03, 1.1542e-03, -1.0464e-04, 0.0, 0.0, 0.0),
    2: (-14.119, 7.4239e-02, -3.4792e-02, 2.8076e-02, -1.314e-02, 3.5826e-03, -4.1732e-04, 0.0, 0.0, 0.0),
    4: (0.50836, -6.1891e-02, 4.6136e-02, -6.5216e-02, 5.3861e-02, -2.7244e-02, 5.3309e-03, 0.0, 0.0, 0.0),
    5: (-14.492, -1.5422e-02, 2.1772e-02, -4.7562e-02, 4.9222e-02, -3.1346e-02, 8.6791e-03, 0.0, 0.0, 0.0),
    7: (0.0, -2.1323e-02, 1.6263e-02, -5.4311e-02, 5.6434e-02, -3.3829e-02, 8.0442e-03, 0.0, 0.0, 0.0),
    8: (-19.981, -1.195e-01, 3.1605e-02, 2.5784e-02, -7.1363e-02, 5.6897e-02, -2.118e-02, 2.9994e-03, 0.0, 0.0),
    10: (0.0, -3.0457e-02, -7.8239e-02, 1.1072e-01, -1.0545e-01, 5.4839e-02, -1.3739e-02, 1.1497e-03, 0.0, 0.0),
    11: (-2.5567, -5.3053e-02, 1.3397e-02, -1.8843e-02, 1.4056e-02, -7.3919e-03, 2.1795e-03, -2.3505e-04, 0.0, 0.0),
    12: (0.38591, -4.7528e-02, 8.6369e-03, -6.3504e-02, 8.4751e-02, -5.8657e-02, 2.2894e-02, -4.5255e-03, 3.4618e-04, 0.0),
    13: (0.0, -7.2331e-02, 6.5579e-02, -9.2761e-02, 7.4365e-02, -3.6227e-02, 1.0791e-02, -1.8315e-03, 1.5595e-04, -4.8374e-06),
    14: (-0.23243, -7.7736e-02, 1.0036e-01, -9.7416e-02, 6.4373e-02, -2.6351e-02, 6.5435e-03, -9.5469e-04, 7.5044e-05, -2.4492e-06),
    15: (-3.9355, -1.3141e-01, 9.9014e-02, -6.2663e-02, 2.8651e-02, -7.8162e-03, 1.2504e-03, -1.1537e-04, 5.6632e-06, -1.1367e-07),
    16: (-12.732, -4.6814e-02, 1.329e-02, -3.5818e-03, 7.305e-04, -9.4781e-05, 7.6073e-06, -3.6811e-07, 9.8742e-09, -1.1302e-10),
    17: (-4.8657, -2.97e-02, 8.1876e-03, -1.799e-03, 2.7643e-04, -2.9236e-05, 2.0488e-06, -8.9666e-08, 2.2017e-09, -2.3032e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16}  # number: front surface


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
