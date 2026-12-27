"""US12210139B2/embodiment-7: wide-angle lens, 10 elements, 6.51 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.51 / 1.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (94.5078, 0.7, (1.693, 53.2)),  # 1
    (6.2192, 1.273, None),
    (20.1069, 2.617, (1.923, 18.9)),
    (17.0885, 0.231, None),
    (0.0, 0.351, None),  # 5: stop
    (-14.09, 1.691, (1.702, 41.1)),
    (43.1611, 0.005, (1.514, 38.8)),
    (43.1611, 2.285, (1.772, 49.6)),
    (-10.0657, 0.821, None),
    (0.0, -0.721, None),  # 10
    (17.1449, 4.57, (1.697, 55.5)),
    (-7.6073, 0.1, None),
    (37.772, 4.43, (1.729, 54.7)),
    (-7.5545, 0.005, (1.514, 38.8)),
    (-7.5545, 0.7, (1.755, 27.5)),  # 15
    (8.8614, 2.187, None),
    (9.9513, 3.629, (1.729, 54.7)),
    (24.9641, 1.5, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 0.722, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (13.3586, 3.01357e-03, -2.70247e-04, 1.43866e-05, -4.18729e-07, 5.09436e-09),
    2: (-0.326032, 4.57977e-03, -9.54917e-05, -1.161e-05, 2.14976e-06, -5.67885e-08),
    11: (4.59558, -3.39455e-04, 9.40572e-07, -8.05622e-08, 2.02512e-09, -2.41843e-11),
    12: (-0.13339, 2.49727e-04, 5.21954e-08, 1.2262e-07, -3.44513e-09, 6.07674e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 11, 7: 13, 9: 15, 10: 17}  # number: front surface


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
