"""US8405755B2/embodiment-6: miniature camera lens, 4 elements, 3.34 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.34 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.065, None),  # 1: stop
    (1.68712, 0.418, (1.543, 56.5)),
    (-19.97055, 0.579, None),
    (-0.91082, 0.315, (1.634, 23.8)),
    (-2.02641, 0.2, None),  # 5
    (3.39504, 0.51, (1.53, 55.8)),
    (-10.8064, 0.285, None),
    (1.1357, 0.579, (1.53, 55.8)),
    (1.04151, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.09, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.127, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.39268, -3.27156e-02, -2.49289e-01, 1.24939e+00, -5.52896e+00, 5.79063e+00, 5.84683e+00, -1.30278e+01),
    3: (504.75, -1.75829e-01, -1.08063e-01, -3.61736e-01, 1.97487e-01, -1.07211e+00, 3.09656e+00, -3.16889e+00),
    4: (-4.38817, -8.46393e-01, 2.06259e+00, -3.75142e+00, 5.73359e+00, -6.16974e+00, 5.14746e+00, -2.2757e+00),
    5: (0.947141, -2.42659e-01, 9.24382e-01, -1.37414e+00, 1.83588e+00, -1.47635e+00, 6.1887e-01, -8.81877e-02),
    6: (4.79154, -8.24446e-02, 1.21822e-01, -1.48694e-01, 6.28248e-02, 1.86824e-03, -1.01496e-02, 1.9407e-03),
    7: (42.5211, -5.46251e-03, 5.03402e-02, -4.71284e-02, 9.08434e-03, 2.34276e-03, -7.07513e-04, -9.60868e-05),
    8: (-1.73078, -2.32876e-01, 1.23689e-01, -5.80937e-02, 1.84037e-02, -2.78402e-03, 1.42408e-04, 8.75044e-07),
    9: (-2.07179, -1.71353e-01, 7.57171e-02, -2.45796e-02, 3.10244e-03, 6.76002e-04, -2.46936e-04, 2.30363e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
