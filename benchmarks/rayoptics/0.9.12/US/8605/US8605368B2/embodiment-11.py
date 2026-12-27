"""US8605368B2/embodiment-11: miniature camera lens, 5 elements, 2.84 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.84 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.035, None),  # 1: stop
    (1.2198, 0.4, (1.535, 56.3)),
    (10.5263, 0.215, None),
    (-5.8165, 0.165, (1.65, 21.4)),
    (-72.1501, 0.137, None),  # 5
    (-3.7519, 0.185, (1.544, 55.9)),
    (-5.0, 0.285, None),
    (3.5549, 0.291, (1.535, 56.3)),
    (-9.5964, 0.377, None),
    (0.85129, 0.25, (1.535, 56.3)),  # 10
    (0.51311, 0.49, None),
    (0.0, 0.147, (1.517, 64.2)),
    (0.0, 0.249, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.48356, 6.46218e-02, -6.32062e-03, -9.58044e-02, 3.39768e-02, 0.0, 0.0, 0.0),
    3: (-87.0706, -1.00064e-01, 6.43714e-02, -2.64214e-01, 4.42581e-01, 0.0, 0.0, 0.0),
    4: (-8.62441, -9.74958e-02, 2.39915e-01, 1.01268e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, 1.03087e-01, 3.09758e-01, -3.90878e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-58.4402, 5.21222e-02, 1.18863e-01, 5.18111e-01, -6.72042e-01, 0.0, 0.0, 0.0),
    7: (-90.0, -1.55482e-01, 1.31222e-01, 1.69033e-01, 4.58161e-01, 0.0, 0.0, 0.0),
    8: (-21.3299, 3.67746e-01, -1.00449e+00, 1.31262e+00, -1.4574e+00, 5.4874e-01, 0.0, 0.0),
    9: (1.0, 4.35811e-01, -3.63597e-01, -1.97618e-03, -2.03681e-01, 4.5588e-01, -2.74013e-01, 5.30643e-02),
    10: (-16.1287, -5.49149e-01, 4.14866e-01, -1.54485e-01, 3.89389e-02, -7.20487e-03, 5.08947e-04, 0.0),
    11: (-5.88399, -3.17776e-01, 2.17987e-01, -1.11018e-01, 2.48639e-02, -3.77292e-04, -4.58865e-04, 0.0),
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
