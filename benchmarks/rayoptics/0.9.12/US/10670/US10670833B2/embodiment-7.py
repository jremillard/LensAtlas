"""US10670833B2/embodiment-7: wide-angle lens, 6 elements, 2.67 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.67 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.318, 1.921, (1.545, 56)),  # 1
    (2.521, 2.099, None),
    (-32.385, 3.661, (1.614, 26)),
    (-5.033, 0.046, None),
    (0.0, 0.185, None),  # 5: stop
    (8.196, 0.686, (1.66, 20.4)),
    (3.471, 0.444, None),
    (5.879, 1.095, (1.534, 55.9)),
    (11.385, 0.403, None),
    (2.591, 2.657, (1.614, 26)),  # 10
    (-2.41, 0.531, None),
    (-1.093, 1.652, (1.559, 40.4)),
    (-1.956, 0.6, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.827, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.0183, -3.0922e-04, -1.6098e-06, 8.9513e-08, 6.0651e-09, 0.0, 0.0, 0.0),
    2: (0.0057591, -1.9798e-03, -1.0353e-04, -4.2122e-05, -1.3287e-06, 0.0, 0.0, 0.0),
    3: (50.795, 1.4769e-03, -1.4504e-04, -2.5422e-06, -2.4949e-06, 0.0, 0.0, 0.0),
    4: (0.74506, 1.5252e-04, -1.3917e-04, -3.3958e-04, -3.5024e-04, 0.0, 0.0, 0.0),
    6: (-26.369, -3.0602e-02, 2.7819e-03, -9.1288e-06, -2.1741e-04, 0.0, 0.0, 0.0),
    7: (1.9738, -5.5974e-02, 1.0696e-02, -4.7925e-03, 2.0065e-03, -4.9555e-04, 3.7819e-05, 0.0),
    8: (-54.009, 4.9298e-03, -5.6101e-03, 1.1513e-03, 5.1666e-04, -1.7499e-04, 1.4025e-05, 0.0),
    9: (22.771, -6.695e-02, 2.0337e-02, -6.7849e-03, 1.5563e-03, -1.7027e-04, 5.9987e-06, 0.0),
    10: (-7.5273, 8.3077e-03, -9.3158e-03, 3.5232e-03, -7.9571e-04, 1.1301e-04, -7.3605e-06, 0.0),
    11: (-0.42779, 5.0978e-02, -1.801e-02, 2.8901e-03, 1.1174e-04, -8.5412e-05, 8.5415e-06, -2.36e-07),
    12: (-2.3217, 6.0573e-02, -5.5597e-02, 2.3558e-02, -5.4959e-03, 7.1486e-04, -4.8666e-05, 1.377e-06),
    13: (-2.5633, 5.6966e-02, -2.4332e-02, 6.8101e-03, -1.1454e-03, 1.0993e-04, -5.6134e-06, 1.2567e-07),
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
