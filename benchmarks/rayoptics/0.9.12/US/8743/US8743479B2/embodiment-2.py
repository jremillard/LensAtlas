"""US8743479B2/embodiment-2: miniature camera lens, 5 elements, 3.19 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.19 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.188, None),  # 1: stop
    (1.27773, 0.395, (1.569, 71.3)),
    (3.8361, 0.313, None),
    (7.5472, 0.241, (1.64, 23.3)),
    (2.23227, 0.07, None),  # 5
    (15.1445, 0.513, (1.535, 56.3)),
    (-1.57147, 0.284, None),
    (-0.87122, 0.26, (1.64, 23.3)),
    (-0.88434, 0.038, None),
    (9.9559, 0.787, (1.535, 56.3)),  # 10
    (1.25704, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0790471, 1.12475e-02, 7.19942e-02, -2.2067e-01, 6.06383e-01, -5.99589e-01, 2.4718e-02, 0.0),
    3: (-1.0, -2.09222e-02, 5.55385e-02, -2.3593e-01, 2.09463e-01, 2.86046e-01, -1.35362e+00, 0.0),
    4: (1.53756, -4.46192e-01, 2.19461e-01, -1.16058e+00, 1.301e+00, 1.39589e-02, -2.03336e+00, 0.0),
    5: (-4.68073, -3.64959e-01, 2.8586e-01, -4.17818e-01, 1.43313e-01, 8.59301e-02, -6.91974e-02, 0.0),
    6: (3.0, -1.17083e-01, 6.91015e-02, 5.31437e-01, -2.90983e-01, -1.70702e+00, 3.07517e+00, -1.62961e+00),
    7: (0.774462, -2.59135e-02, 4.76826e-02, 7.18804e-02, 5.28158e-01, -6.29406e-01, 2.00135e-01, 0.0),
    8: (-1.69321, 4.28995e-01, -9.08329e-01, 1.08198e+00, -8.47266e-01, 2.26229e-01, 1.36215e-01, -2.39688e-01),
    9: (-0.707472, 4.97011e-01, -4.83916e-01, 1.73467e-01, 1.68004e-01, -1.05813e-01, -1.12473e-01, 9.40263e-02),
    10: (-0.897299, -3.68817e-01, 1.1785e-01, -8.48597e-02, 4.35395e-02, 1.17419e-03, -1.33819e-02, 1.21652e-02),
    11: (-9.27057, -1.20011e-01, 5.45345e-02, -2.49726e-02, 6.79218e-03, -1.06902e-03, 7.23327e-05, 0.0),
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
