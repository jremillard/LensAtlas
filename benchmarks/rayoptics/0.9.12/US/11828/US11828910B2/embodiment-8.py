"""US11828910B2/embodiment-8: wide-angle lens, 5 elements, 2.92 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.92 / 2.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.009, None),  # 1: stop
    (1.987, 0.665, (1.545, 56.1)),
    (103.236, 0.08, None),
    (0.0, 0.185, None),
    (8.922, 0.2, (1.686, 18.4)),  # 5
    (4.785, 0.203, None),
    (-40.233, 0.329, (1.566, 37.4)),
    (1.848, 0.113, None),
    (1.73, 0.563, (1.544, 56)),
    (-1.077, 0.293, None),  # 10
    (4.285, 0.338, (1.545, 56.1)),
    (0.747, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.222, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-12.458, 1.2354e-01, 1.5094e-01, -2.7383e+00, 1.0529e+01, -1.8915e+01, 1.295e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.6593e-01, -3.0381e-01, 1.0891e+00, -3.13e+00, 5.4809e+00, -3.5793e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.223e-01, -5.037e-01, 2.3256e-01, 3.4138e-01, 2.1254e+00, -2.4102e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (14.063, -1.1529e-02, -6.7189e-01, 1.2813e+00, -1.4466e+00, 1.3973e+00, -6.1376e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -3.7376e-01, 9.3812e-01, -1.1749e+00, 2.3908e-01, 1.3551e+00, -2.1557e+00, 1.5587e+00, -4.6266e-01, 0.0, 0.0, 0.0, 0.0),
    8: (-12.885, -4.623e-01, -5.0189e-01, 3.523e+00, -9.5414e+00, 1.5664e+01, -1.5967e+01, 9.798e+00, -3.2804e+00, 4.5603e-01, 0.0, 0.0, 0.0),
    9: (-1.2787, 8.3945e-02, -1.1212e+00, 3.1104e+00, -5.4948e+00, 6.491e+00, -5.2229e+00, 2.8539e+00, -1.0362e+00, 2.3848e-01, -3.1434e-02, 1.806e-03, -1.6946e-06),
    10: (-1.0, 6.1823e-01, -8.2248e-01, 1.0972e+00, -1.1378e+00, 8.0423e-01, -3.7674e-01, 1.1514e-01, -2.2064e-02, 2.4037e-03, -1.134e-04, 0.0, 0.0),
    11: (0.35039, -4.8727e-01, 4.6632e-03, 7.692e-01, -1.141e+00, 9.4478e-01, -5.1294e-01, 1.9004e-01, -4.8337e-02, 8.3033e-03, -9.2027e-04, 5.9389e-05, 0.0),
    12: (-4.3978, -3.5776e-01, 3.8211e-01, -2.6007e-01, 1.101e-01, -2.339e-02, -2.1399e-03, 3.1888e-03, -1.0671e-03, 1.976e-04, -2.1779e-05, 1.3392e-06, -3.5449e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
