"""US9366845B2/embodiment-12: miniature camera lens, 7 elements, 4.11 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.11 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.225, 0.449, (1.572, 56)),  # 1
    (-8.686, 0.12, None),
    (-11.334, 0.28, (1.614, 25.6)),
    (-20.802, 0.021, None),
    (0.0, 0.082, None),  # 5: stop
    (2.316, 0.303, (1.544, 55.9)),
    (2.308, 0.351, None),
    (4.401, 0.576, (1.535, 55.7)),
    (-6.516, 0.293, None),
    (-1.87, 0.285, (1.634, 23.8)),  # 10
    (-4.245, 0.278, None),
    (2.684, 0.775, (1.535, 55.7)),
    (354.425, 0.796, None),
    (1.96, 0.391, (1.53, 55.8)),
    (1.048, 0.55, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.159, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-52.34, -9.3247e-03, 2.8083e-03, 8.8228e-03, -7.7192e-03, 2.6154e-03, -4.6711e-04, 0.0),
    2: (-14.07, -6.3047e-02, 1.0233e-01, -8.5855e-02, 4.2245e-02, -1.2341e-02, 1.5302e-03, 0.0),
    3: (-65.0, -6.8302e-02, 1.1349e-01, -1.2184e-01, 5.1446e-02, 6.9862e-03, -7.8363e-03, 0.0),
    4: (-44.176, 2.1605e-02, -5.5147e-02, 7.9171e-02, -1.0089e-01, 7.2785e-02, -1.716e-02, 0.0),
    6: (-5.8692, 1.253e-02, -1.8222e-02, -1.3389e-02, -1.7729e-02, 2.2049e-02, -1.1286e-02, 0.0),
    7: (-10.396, -2.6355e-02, -2.5235e-02, -7.312e-03, -1.0174e-02, -6.7181e-07, -4.4927e-08, 0.0),
    8: (-44.804, 5.4948e-03, -1.8601e-02, -7.1373e-03, 3.1339e-03, 6.075e-04, -1.1776e-06, 0.0),
    9: (13.926, -5.1982e-02, 1.9219e-02, -2.0654e-02, -1.4377e-02, 2.0303e-02, -6.2652e-03, 1.1131e-03),
    10: (0.635, -8.4509e-03, 6.8293e-02, -7.6621e-02, 4.4943e-02, -8.9572e-03, 2.2942e-03, -1.2373e-04),
    11: (-0.62043, -7.9694e-02, 8.4533e-02, -5.2667e-02, 2.3686e-02, -5.1959e-03, 7.38e-04, 0.0),
    12: (-12.794, -1.9305e-02, 1.1579e-02, -1.2507e-02, 5.002e-03, -1.3328e-03, 1.5503e-04, 0.0),
    13: (-90.0, -2.5445e-03, 5.5787e-03, -4.9614e-03, 1.1975e-03, -1.1561e-04, 3.2093e-06, 0.0),
    14: (-11.696, -1.9325e-01, 5.6105e-02, -1.0266e-02, 1.4753e-03, -1.4985e-04, 9.2933e-06, -2.9255e-07),
    15: (-4.1576, -1.0658e-01, 4.4921e-02, -1.3408e-02, 2.4798e-03, -2.7587e-04, 1.6756e-05, -4.2257e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
