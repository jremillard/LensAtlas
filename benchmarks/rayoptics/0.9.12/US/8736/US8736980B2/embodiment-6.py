"""US8736980B2/embodiment-6: wide-angle lens, 5 elements, 1.35 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.35 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.452, 0.877, (1.535, 56.3)),  # 1
    (5.566, 0.225, None),
    (-1.89, 0.257, (1.535, 56.3)),
    (-1.277, -0.031, None),
    (0.0, 0.135, None),  # 5: stop
    (1.735, 0.927, (1.544, 55.9)),
    (-0.598, 0.144, None),
    (-0.283, 0.23, (1.64, 23.3)),
    (-0.978, 0.045, None),
    (0.46, 0.44, (1.544, 55.9)),  # 10
    (1.009, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-18.581, 1.46e-01, -5.591e-02, 9.8809e-03, 1.0668e-02, -6.9053e-03, 1.4013e-03, 0.0),
    2: (2.0, 5.9395e-01, 5.3776e-01, -1.4669e+00, 2.98e+00, 1.0619e+01, 5.8877e+00, 0.0),
    3: (-4.1157, -2.5729e-01, -2.44e+00, 9.9117e+00, -3.6134e+01, 3.5927e+01, 9.4526e-07, 0.0),
    4: (-2.3802, -8.1378e-01, -1.6305e+00, 2.6246e+01, -1.1054e+02, 3.7781e+01, 3.9798e-08, 0.0),
    6: (-2.1443, -4.5108e-01, 3.5763e+00, -3.5488e+01, 2.0513e+02, -6.365e+02, 8.1414e+02, 0.0),
    7: (-6.3568, -2.6018e+00, 8.804e+00, -2.3798e+01, 3.5528e+01, -2.9929e+01, 1.516e+01, 0.0),
    8: (-3.0785, -3.2962e+00, 1.8762e+01, -5.8018e+01, 9.4388e+01, -7.8751e+01, 2.7736e+01, 1.5891e-01),
    9: (-0.19324, -7.883e-01, 6.8156e+00, -1.586e+01, 2.0799e+01, -1.4769e+01, 4.4039e+00, 1.0221e-01),
    10: (-5.9921, 1.9762e-02, -4.5851e-01, 7.883e-01, -8.0566e-01, 4.7194e-01, -1.4134e-01, 0.0),
    11: (-0.77107, -2.9422e-01, -2.2431e-01, 6.0008e-01, -6.0749e-01, 3.2564e-01, -9.2155e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
