"""US8422146B1/embodiment-10: miniature camera lens, 4 elements, 3.01 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.01 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.92492, 0.378, (1.543, 56.5)),  # 1
    (-13.4228, 0.015, None),
    (0.0, 0.425, None),  # 3: stop
    (-3.9879, 0.2, (1.614, 25.6)),
    (21.9298, 0.194, None),  # 5
    (-2.6301, 0.944, (1.514, 56.8)),
    (-0.65626, 0.242, None),
    (-17.1601, 0.36, (1.534, 55.1)),
    (0.96496, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.701, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-28.5857, 4.00739e-01, -1.14666e+00, 1.84688e+00, -2.36072e+00, 1.05683e+00, -2.66877e-01),
    2: (-22.336, -9.68927e-02, -1.00285e-01, -1.05269e+00, 4.0056e+00, -7.41587e+00, 5.5252e+00),
    4: (0.112, -2.70751e-01, 1.29048e+00, -1.07946e+01, 4.20106e+01, -8.60602e+01, 7.18554e+01),
    5: (-18.325, 3.01513e-02, -4.99456e-01, 2.83453e+00, -8.4586e+00, 1.18115e+01, -6.38511e+00),
    6: (7.77428, 5.70846e-03, 6.17317e-01, -1.75823e+00, 5.23291e+00, -7.33073e+00, 3.84643e+00),
    7: (-3.86058, -5.67018e-01, 1.10085e+00, -1.54382e+00, 1.25384e+00, -3.02586e-01, -4.7555e-02),
    8: (-17.732, -5.05183e-02, -1.00421e-02, 4.32197e-02, -2.29544e-02, 5.25084e-03, -4.95588e-04),
    9: (-7.81679, -1.39302e-01, 7.91165e-02, -3.70996e-02, 1.06012e-02, -1.51944e-03, 6.88085e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
