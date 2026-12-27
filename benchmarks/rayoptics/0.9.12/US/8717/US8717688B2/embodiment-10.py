"""US8717688B2/embodiment-10: miniature camera lens, 5 elements, 3.23 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.23 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.242, 0.465, (1.544, 55.9)),  # 1
    (8.224, 0.03, None),
    (0.0, 0.146, None),  # 3: stop
    (-2.607, 0.23, (1.64, 23.3)),
    (28.472, 0.193, None),  # 5
    (1.594, 0.383, (1.544, 55.9)),
    (4.834, 0.28, None),
    (-1.815, 0.458, (1.544, 55.9)),
    (-2.06, 0.255, None),
    (2.752, 0.776, (1.535, 56.3)),  # 10
    (1.325, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.156, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6404, 6.1185e-02, 3.3692e-01, -1.5793e+00, 3.5503e+00, -4.0862e+00, 1.3279e+00),
    2: (-1.0, -9.6201e-02, 5.75e-02, -1.1216e-01, -1.2165e+00, 2.1859e+00, -1.1136e+00),
    4: (-0.54737, 7.6749e-03, 6.5308e-01, -1.4758e+00, 1.0215e+00, 7.2879e-01, -7.665e-01),
    5: (-27.564, -1.2412e-01, 1.1582e+00, -1.8586e+00, 8.9098e-01, 1.7509e+00, -1.2268e+00),
    6: (-8.0375, -1.7291e-01, 4.3501e-01, -1.8865e+00, 4.5985e+00, -7.1322e+00, 4.192e+00),
    7: (1.0, -1.1241e-01, -4.4549e-01, 1.0626e+00, -1.6281e+00, 1.1385e+00, -2.4882e-01),
    8: (-0.61249, -3.3807e-02, -4.4535e-01, 5.1335e-01, 9.6866e-01, -1.4748e+00, 5.119e-01),
    9: (-0.82024, -3.8823e-01, 5.8986e-01, -9.583e-01, 1.381e+00, -9.082e-01, 2.0261e-01),
    10: (-43.61, -4.5796e-01, 1.7899e-01, 7.8678e-02, -1.1402e-01, 1.9956e-02, -1.7193e-03),
    11: (-4.8186, -2.2019e-01, 1.6443e-01, -9.1522e-02, 3.1905e-02, -6.6599e-03, 6.1067e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
