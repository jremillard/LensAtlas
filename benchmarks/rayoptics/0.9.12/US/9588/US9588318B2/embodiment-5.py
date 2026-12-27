"""US9588318B2/embodiment-5: miniature camera lens, 6 elements, 4.61 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.61 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.416, None),  # 1: stop
    (1.73, 0.601, (1.544, 55.9)),
    (7.667, 0.062, None),
    (4.188, 0.25, (1.639, 23.5)),
    (2.346, 0.285, None),  # 5
    (7.492, 0.647, (1.544, 55.9)),
    (-189.243, 0.426, None),
    (-19.526, 0.304, (1.639, 23.5)),
    (41.619, 0.181, None),
    (5.631, 0.546, (1.639, 23.5)),  # 10
    (6.044, 0.285, None),
    (2.68, 0.818, (1.544, 55.9)),
    (1.789, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.312, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.62599, -1.09e-02, -2.0836e-02, 5.7545e-02, -1.0391e-01, 8.2912e-02, -2.6496e-02, 0.0),
    3: (-37.106, -1.1351e-01, 2.4102e-01, -3.121e-01, 2.7433e-01, -1.4135e-01, 2.847e-02, 0.0),
    4: (-29.156, -1.6068e-01, 3.1515e-01, -3.8742e-01, 3.5022e-01, -1.9895e-01, 4.8655e-02, 0.0),
    5: (-19.144, 6.9451e-02, -6.9465e-02, 1.5484e-01, -1.6026e-01, 8.4917e-02, -1.1622e-02, 0.0),
    6: (-1.0, -2.8674e-02, 4.4531e-02, -1.7894e-01, 3.7934e-01, -4.473e-01, 2.7316e-01, -6.376e-02),
    7: (5.0, -2.1459e-02, 2.3335e-02, -1.1893e-02, -8.107e-02, 1.3649e-01, -8.8641e-02, 2.2025e-02),
    8: (-5.9534, -7.5656e-02, 9.7229e-02, -9.549e-02, 3.4427e-02, -1.5905e-03, -2.9925e-03, 0.0),
    9: (-7.8321, -4.5283e-02, -9.3254e-03, 2.5329e-02, -1.9816e-02, 6.749e-03, -8.4487e-04, 0.0),
    10: (-59.144, 1.008e-01, -1.6142e-01, 1.0155e-01, -4.0367e-02, 8.3204e-03, -6.5668e-04, 0.0),
    11: (-83.644, 4.9526e-02, -5.5982e-02, 2.1728e-02, -5.2047e-03, 6.733e-04, -3.4878e-05, 0.0),
    12: (-1.5175, -1.9498e-01, 6.1356e-02, -1.1823e-02, 1.7931e-03, -2.056e-04, 1.4429e-05, -4.3906e-07),
    13: (-2.8741, -1.1956e-01, 4.5005e-02, -1.3326e-02, 2.5463e-03, -2.8665e-04, 1.7327e-05, -4.3304e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
