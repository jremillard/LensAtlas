"""US9746644B2/table-1: miniature camera lens, 7 elements, 4.302 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.302 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1079.499964, 2.276, (1.565, 58)),  # 1
    (8.304149657, 4.552, None),
    (14.39130913, 5.24, (1.65, 21.4)),
    (130.0869482, 0.162, None),
    (8.167310118, 0.837, (1.65, 21.4)),  # 5
    (6.944477468, 1.45, None),
    (0.0, 0.477, None),  # 7: stop
    (121.5965254, 2.002, (1.565, 58)),
    (-5.755749302, 1.515, None),
    (-86.27705938, 4.271, (1.565, 58)),  # 10
    (-3.942936258, 0.05, None),
    (4.867364751, 0.3, (1.65, 21.4)),
    (2.220604983, 0.211, None),
    (1.892510651, 1.118, (1.65, 21.4)),
    (2.224128115, 1.4, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.917, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (25.0, 5.236918e-06, -3.014384e-08, -2.4874e-10, 1.17e-12),
    2: (-0.4711931, -2.117558e-04, -1.83867e-06, 9.60591e-09, -8.256e-11),
    3: (1.531617, 7.146736e-05, 2.334364e-06, -7.479362e-08, 1.70157e-09),
    4: (-11.53034, 4.353586e-04, 1.400287e-05, -1.688929e-07, 3.829807e-08),
    5: (-2.915013, 5.793768e-04, 2.112652e-04, -1.344586e-05, 1.000482e-06),
    6: (4.886991, -3.756697e-04, 3.901218e-04, -4.925422e-05, 4.139741e-06),
    8: (-34.59463, -1.292614e-03, -1.602381e-05, -8.452359e-06, 7.243999e-07),
    9: (-7.549291, -5.583548e-03, 1.94711e-04, -1.486947e-05, -6.501246e-08),
    10: (-50.0, 1.240671e-04, -4.949077e-05, 2.088854e-06, -1.438383e-08),
    11: (-1.740728, 6.467538e-04, -4.981838e-05, 9.129031e-07, 7.10855e-09),
    12: (-4.70965, -1.872317e-03, -1.523141e-05, -2.169414e-06, -2.308304e-08),
    13: (-4.509781, -8.96731e-04, -2.688331e-05, -8.324958e-07, -6.18425e-09),
    14: (-3.427137, -3.189453e-03, -1.058126e-05, 1.760103e-06, -4.730294e-08),
    15: (-3.215123, -2.815022e-03, 1.88458e-05, -1.017223e-08, 3.66e-12),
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
