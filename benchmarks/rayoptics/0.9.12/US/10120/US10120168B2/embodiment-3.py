"""US10120168B2/embodiment-3: camera lens, 4 elements, 14.881 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 14.881 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.625, None),  # 1: stop
    (5.484975761, 1.5, (1.544, 55.96)),
    (7.548298911, 0.2, None),
    (7.540292228, 0.4, (1.66, 20.4)),
    (4.999008811, 0.2, None),  # 5
    (4.927195088, 2.957, (1.544, 55.96)),
    (24.76276558, 4.87, None),
    (-83.09001282, 1.981, (1.66, 20.4)),
    (15.92921732, 1.592, None),
    (0.0, 0.5, (1.517, 64.13)),  # 10
    (0.0, 1.297, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.911057, 1.288762e-03, -5.616615e-05, 3.034704e-06, -1.502639e-07, 1.24139e-09),
    3: (0.0, -1.869559e-03, 2.963861e-05, -6.223158e-07, -4.019777e-08, 4.6525e-10),
    4: (0.0, 1.593663e-03, -1.529636e-04, 3.529532e-06, -2.635198e-09, -1.063759e-10),
    5: (0.0, 2.557932e-04, -7.819835e-05, 1.76862e-06, -3.690125e-08, -2.433983e-09),
    6: (0.0, -3.115811e-03, 1.372394e-04, -2.160917e-06, 2.439687e-08, -3.704085e-09),
    7: (0.0, -4.680647e-04, 9.812552e-06, 6.795553e-07, 1.835976e-08, 6.682079e-10),
    8: (0.0, -6.372441e-03, -2.505242e-04, 1.511327e-05, -2.424801e-06, -5.334218e-08),
    9: (-30.50561, -4.480463e-03, 1.850702e-05, -4.089719e-06, 1.907314e-07, -3.990381e-09),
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
