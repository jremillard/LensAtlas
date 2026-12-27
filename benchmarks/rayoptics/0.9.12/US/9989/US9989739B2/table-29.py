"""US9989739B2/table-29: camera lens, 7 elements, 3.258 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.258 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.54455294, 1.817, (1.639, 44.87)),  # 1
    (9.563703538, 3.906, None),
    (10.51599957, 1.6, (1.565, 58)),
    (3.722990307, 5.905, None),
    (-441.4045693, 10.282, (1.921, 23.96)),  # 5
    (-15.60164985, 1.766, None),
    (0.0, 3.181, None),  # 7: stop
    (13.30977409, 4.441, (1.497, 81.61)),
    (-10.79480938, 0.05, None),
    (-36.99013018, 2.399, (1.65, 21.4)),  # 10
    (7.791978477, 0.249, None),
    (11.90107334, 4.804, (1.497, 81.61)),
    (-15.75969418, 0.05, None),
    (8.042236431, 7.792, (1.565, 58)),
    (38.47659351, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-4.733814, -1.421581e-04, -7.680498e-07, 9.572342e-09, -2.342519e-11),
    4: (-0.7650211, -5.453844e-04, -3.610947e-06, -1.497933e-07, -1.423417e-09),
    10: (-50.0, -1.080047e-03, 1.668178e-05, -2.501339e-07, 1.546893e-09),
    11: (-2.277705, -5.124863e-04, 1.770821e-05, -2.872909e-07, 2.181836e-09),
    14: (-0.4231148, -6.608717e-05, -2.428701e-06, 3.857661e-08, -1.423e-09),
    15: (50.0, 3.829046e-04, -1.066181e-05, -6.535817e-07, 1.180745e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
