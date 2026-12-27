"""US10495850B2/embodiment-5: miniature camera lens, 6 elements, 4.09 mm, f/2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.09 / 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.486, 0.6, (1.589, 61.3)),  # 1
    (2.484, 1.572, None),
    (5.22, 2.81, (1.788, 47.5)),
    (-8.498, 0.038, None),
    (0.0, 0.04, None),  # 5: stop
    (8.842, 0.401, (1.642, 22.5)),
    (2.527, 0.239, None),
    (5.166, 1.701, (1.544, 56)),
    (-2.261, 0.04, None),
    (2.394, 0.445, (1.566, 37.4)),  # 10
    (1.847, 1.541, None),
    (-178.571, 0.46, (1.614, 26)),
    (3.993, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.407, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-49.573, -6.6354e-02, 2.78e-02, -8.9884e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-1.4436, -6.7866e-02, 5.8504e-03, 3.0653e-02, -2.4379e-02, 6.1145e-03, 0.0, 0.0),
    8: (-41.395, 3.9213e-02, -3.8969e-02, 2.3461e-02, -6.3476e-03, 6.859e-04, 0.0, 0.0),
    9: (-0.78579, 8.8971e-04, -7.8166e-03, 5.4549e-03, -2.5857e-03, 5.9483e-04, -2.7e-05, 0.0),
    10: (-4.3884, -4.9648e-03, -1.0471e-02, 3.8122e-03, -1.5016e-03, 3.6088e-04, -3.5484e-05, 0.0),
    11: (-1.6536, -2.6337e-02, 4.5244e-03, -2.3282e-03, 8.8988e-04, -1.6904e-04, 1.5614e-05, -5.6727e-07),
    12: (-90.0, -6.8975e-02, 1.3667e-02, -2.1905e-03, 5.6965e-04, -1.3557e-04, 1.8967e-05, -1.0533e-06),
    13: (-17.549, -3.7159e-02, 6.0236e-03, -6.1848e-04, 2.1759e-05, 2.9732e-06, -4.3636e-07, 1.9684e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
