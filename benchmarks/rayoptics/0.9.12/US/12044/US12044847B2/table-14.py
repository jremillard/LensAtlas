"""US12044847B2/table-14: miniature camera lens, 5 elements, 2.788 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.788 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.84219, 6.117399, (1.497, 81.61)),  # 1
    (12.62555, 5.924382, None),
    (-37.0327, 3.429817, (1.565, 54.5)),
    (5.88556, 5.305191, None),
    (17.99395, 14.79391, (1.565, 58)),  # 5
    (-5.76903, -0.4855, None),
    (0.0, 0.535498, None),  # 7: stop
    (8.19404, 4.011739, (1.565, 58)),
    (-3.84363, 0.050366, None),
    (-4.34991, 2.088275, (1.661, 20.4)),  # 10
    (16.6609, 0.6, None),
    (0.0, 0.5, (1.517, 64.13)),
    (0.0, 3.254927, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.131249, 3.99823e-05, 9.03636e-08, 1.91025e-09, -1.18567e-11),
    4: (-0.069541, -8.55712e-04, -1.96175e-06, -1.39344e-08, -4.1709e-09),
    5: (-0.324555, -9.07093e-04, -1.02465e-05, -8.18157e-08, -2.42621e-09),
    6: (0.009216, 8.80963e-04, 3.14497e-05, -3.15863e-06, 1.44613e-07),
    8: (-0.292346, -1.02138e-03, -1.18559e-04, 1.34404e-05, -2.80681e-06),
    9: (-0.18604, 4.33629e-03, -2.91588e-04, 9.11419e-06, 1.28365e-07),
    10: (-6.17195, 1.58379e-03, -1.81549e-04, -1.18213e-05, 1.92716e-06),
    11: (27.541383, 7.56932e-03, -7.83858e-04, 4.7912e-05, -1.73591e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
