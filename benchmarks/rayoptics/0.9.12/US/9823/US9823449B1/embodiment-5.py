"""US9823449B1/embodiment-5: miniature camera lens, 5 elements, 5.9 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.9 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.4, 1.08, (1.515, 57)),  # 1
    (-4.37, 0.07, None),
    (-4.6, 0.23, (1.615, 25)),
    (2.99, 0.17, None),
    (0.0, 0.53, None),  # 5: stop
    (7.91, 0.23, (1.545, 56)),
    (5.27, 0.91, None),
    (-6.81, 0.25, (1.545, 56)),
    (6.27, 0.24, None),
    (-23.72, 0.74, (1.633, 23)),  # 10
    (-20.95, 0.27, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.58732, 2.5692e-02, 8.349e-03, 7.2297e-03, -1.8779e-03, 1.3609e-03, 7.6336e-04, 0.0),
    2: (8.2531, 1.2985e-01, -8.6917e-02, 8.1045e-02, -5.0788e-02, 1.4639e-02, 0.0, 0.0),
    3: (-4.512, 4.9161e-02, 2.1254e-02, -3.0069e-02, 1.4132e-02, 1.1531e-03, 0.0, 0.0),
    4: (-10.0, 1.2739e-02, 1.2162e-01, 1.1759e-01, -4.1232e-01, 4.8813e-01, -2.4355e-02, 0.0),
    6: (7.5231, -2.2463e-01, 1.7012e-01, -2.731e-01, 4.2793e-01, -3.1393e-02, -1.9988e-01, 0.0),
    7: (-12.345, -1.4955e-01, 1.644e-01, -2.3204e-01, 4.3961e-01, -3.0676e-01, 6.7382e-02, 0.0),
    8: (12.317, -1.1925e-01, -1.6357e-01, 2.4355e-01, -2.0889e-01, 9.3651e-02, -1.9744e-02, 0.0),
    9: (-41.056, -1.3694e-02, -1.4655e-01, 1.7228e-01, -1.1071e-01, 3.5971e-02, -5.2263e-03, 1.2526e-04),
    10: (-30.0, 2.1519e-03, 7.884e-04, -5.4721e-04, -1.4627e-03, 2.3987e-04, 1.8521e-05, 0.0),
    11: (-20.0, -9.5332e-02, 3.6875e-02, -1.0355e-02, 2.3578e-03, -4.9212e-04, 4.3402e-05, 0.0),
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
