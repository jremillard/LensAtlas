"""US8514501B2/table-1: miniature camera lens, 5 elements, 2.96 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.96 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.56053, 0.471, (1.544, 55.9)),  # 1
    (-3.4277, -0.031, None),
    (0.0, 0.081, None),  # 3: stop
    (-3.1112, 0.25, (1.64, 23.3)),
    (-100.0, 0.291, None),  # 5
    (-61.1592, 0.25, (1.64, 23.3)),
    (4.0073, 0.224, None),
    (-3.6956, 0.742, (1.544, 55.9)),
    (-0.60858, 0.154, None),
    (-10.2053, 0.323, (1.544, 55.9)),  # 10
    (0.73951, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.437, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.63234, 2.79299e-01, -5.95445e-01, 9.11045e-01, -1.16479e+00, 2.99142e-01, 1.89624e-01, 0.0),
    2: (-47.698, 8.63586e-02, -2.19568e-01, -3.9527e-01, 1.59673e+00, -2.4912e+00, 1.41639e+00, 0.0),
    4: (-40.5915, 2.54635e-01, -5.79541e-01, 1.33309e+00, -3.1376e+00, 5.14231e+00, -4.51671e+00, 0.0),
    5: (-50.0, 2.20905e-02, -5.8511e-01, 1.58396e+00, -3.59516e+00, 2.92942e+00, -1.14527e+00, 0.0),
    6: (-0.00000000000443769, -7.02298e-01, 5.36732e-01, -4.65739e+00, 1.18501e+01, -9.85909e+00, 0.0, 0.0),
    7: (-43.2669, -4.12376e-01, 7.76021e-01, -3.28316e+00, 7.97495e+00, -9.88916e+00, 6.7089e+00, -2.04553e+00),
    8: (-47.4683, -2.46751e-01, 6.96294e-01, -1.39507e+00, 1.41371e+00, -4.37903e-01, -1.12801e-01, 0.0),
    9: (-3.31359, -4.02688e-01, 5.3805e-01, -5.44598e-01, 4.2784e-01, -1.30749e-01, 0.0, 0.0),
    10: (-3.24994, -2.4321e-01, 1.68956e-01, -2.21447e-02, -4.04438e-02, 2.36383e-02, -3.82162e-03, 0.0),
    11: (-6.77042, -2.19011e-01, 1.64993e-01, -9.11143e-02, 3.12686e-02, -6.17947e-03, 5.28438e-04, 0.0),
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
