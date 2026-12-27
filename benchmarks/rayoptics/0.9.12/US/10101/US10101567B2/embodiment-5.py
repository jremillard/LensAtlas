"""US10101567B2/embodiment-5: miniature camera lens, 5 elements, 2.583 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.583 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (121.0713015, 1.123, (1.565, 58)),  # 1
    (10.73882962, 9.941, None),
    (-17.51288505, 1.342, (1.565, 58)),
    (6.057528058, 3.379, None),
    (0.0, 0.023, None),  # 5: stop
    (13.1152926, 2.979, (1.565, 58)),
    (-3.562236175, 0.05, None),
    (5.608987826, 2.157, (1.565, 58)),
    (-3.601823934, 0.05, None),
    (-9.61887433, 0.589, (1.661, 20.4)),  # 10
    (3.216343606, 0.6, None),
    (0.0, 0.5, (1.517, 64.13)),
    (0.0, 3.145, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.096638, 1.423236e-05, -4.688942e-09, 1.105885e-12, 3.681933e-13),
    2: (-0.1736442, -3.198816e-04, 5.498503e-07, 2.980582e-09, -3.181181e-11),
    3: (4.616371, 1.883255e-03, 4.54343e-05, -4.057059e-06, 5.679644e-08),
    4: (-1.741697, 9.548778e-03, 4.725792e-04, 2.2383e-05, 1.637049e-05),
    6: (49.20524, -7.173599e-03, -1.027153e-04, -3.232394e-04, 3.649625e-06),
    7: (-0.4090187, 2.504421e-03, -6.158708e-05, -2.398587e-05, 3.054398e-07),
    8: (-1.155536, 9.150915e-04, 4.423606e-04, -5.138777e-05, 5.763998e-07),
    9: (-2.76858, 1.778559e-03, -1.046906e-04, -3.626403e-05, 3.37066e-06),
    10: (-31.44677, -3.566682e-03, -8.243487e-04, 9.531651e-05, 2.236222e-06),
    11: (-1.673261, 5.105067e-03, -1.518376e-03, 3.339651e-04, -1.497535e-05),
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
