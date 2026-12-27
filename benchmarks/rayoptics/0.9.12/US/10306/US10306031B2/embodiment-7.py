"""US10306031B2/embodiment-7: miniature camera lens, 4 elements, 7.63 mm, f/2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.63 / 2.71

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 3.6, (1.517, 64.2)),  # 1
    (0.0, 0.5, None),
    (0.0, -0.419, None),  # 3: stop
    (2.238, 1.799, (1.545, 56)),
    (-3.722, 0.13, None),  # 5
    (-1.857, 0.464, (1.584, 28.2)),
    (-19.321, 0.741, None),
    (-6.277, 0.823, (1.614, 26)),
    (-1.786, 0.141, None),
    (-0.972, 0.485, (1.582, 30.2)),  # 10
    (-2.027, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 2.081, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-0.46728, -9.5886e-04, 1.8292e-03, -4.6778e-03, 2.5079e-03, -7.7716e-04, 0.0, 0.0),
    5: (4.174, 2.7697e-02, -1.7606e-02, -5.0907e-03, 1.0979e-02, -4.6423e-03, 7.2472e-04, 0.0),
    6: (-1.4607, 1.9909e-01, -1.6882e-01, 1.054e-01, -4.7155e-02, 1.4407e-02, -2.0556e-03, 0.0),
    7: (-17.12, 1.8355e-01, -9.7242e-02, 2.0412e-02, 3.9669e-02, -3.9811e-02, 1.2002e-02, 0.0),
    8: (-44.624, -7.9442e-02, -6.1898e-03, -6.6453e-02, 6.7891e-02, -5.3758e-02, 1.47e-02, 0.0),
    9: (0.56214, -2.8021e-02, 5.1645e-02, -5.5644e-02, 6.3185e-02, -3.1204e-02, 7.1824e-03, 0.0),
    10: (-0.64173, 1.462e-01, 5.0804e-02, -1.0706e-01, 1.1735e-01, -6.1115e-02, 1.7421e-02, -2.2411e-03),
    11: (0.044882, 9.9504e-02, 1.0346e-03, -4.01e-02, 3.3687e-02, -1.5074e-02, 3.7289e-03, -3.8893e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10}  # number: front surface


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
