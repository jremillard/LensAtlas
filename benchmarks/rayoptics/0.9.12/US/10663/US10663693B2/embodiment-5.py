"""US10663693B2/embodiment-5: miniature camera lens, 7 elements, 4.86 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.86 / 1.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.55, None),  # 1: stop
    (1.99, 0.847, (1.545, 56)),
    (8.894, 0.042, None),
    (5.237, 0.25, (1.671, 19.3)),
    (3.187, 0.25, None),  # 5
    (6.001, 0.25, (1.671, 19.3)),
    (6.514, 0.1, None),
    (0.0, 0.201, None),
    (749.59, 0.591, (1.544, 56)),
    (-11.619, 0.272, None),  # 10
    (15.482, 0.28, (1.671, 19.3)),
    (4.108, 0.171, None),
    (6.086, 0.631, (1.566, 37.4)),
    (-2.466, 0.524, None),
    (-7.174, 0.35, (1.534, 55.9)),  # 15
    (1.908, 0.5, None),
    (0.0, 0.27, (1.517, 64.2)),
    (0.0, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.30038, 4.1557e-03, -3.0769e-03, 7.0466e-03, -7.3917e-03, 3.7685e-03, -8.8179e-04, 0.0, 0.0, 0.0),
    3: (26.129, -1.4443e-01, 2.4042e-01, -2.3146e-01, 1.2295e-01, -3.4635e-02, 3.9204e-03, 0.0, 0.0, 0.0),
    4: (-0.033015, -1.7319e-01, 3.1134e-01, -3.1098e-01, 1.7603e-01, -5.2474e-02, 6.6658e-03, 0.0, 0.0, 0.0),
    5: (-1.4233, -6.3939e-02, 1.0929e-01, -9.1054e-02, 2.3891e-02, 2.581e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-44.056, -3.4604e-02, 2.0715e-02, -4.2503e-02, 6.4636e-02, -9.0727e-02, 6.8008e-02, -1.7312e-02, 0.0, 0.0),
    7: (-64.763, -3.3716e-02, 4.4366e-02, -1.365e-01, 2.4744e-01, -2.5524e-01, 1.4183e-01, -3.0084e-02, 0.0, 0.0),
    9: (90.0, -6.6747e-02, 2.4037e-02, -7.6356e-02, 9.0151e-02, -5.9342e-02, 1.665e-02, 0.0, 0.0, 0.0),
    10: (-38.595, -7.4741e-02, -6.0918e-03, 1.2761e-02, -2.9112e-02, 2.0034e-02, -5.5781e-03, 4.6508e-04, 0.0, 0.0),
    11: (20.0, -1.6791e-01, 9.7157e-02, -3.6948e-02, -3.997e-03, -3.317e-03, 6.0802e-03, -1.5403e-03, 0.0, 0.0),
    12: (-25.061, -1.2683e-01, 6.9382e-03, 6.5696e-02, -5.7763e-02, 1.9859e-02, -2.9285e-03, 1.3948e-04, 0.0, 0.0),
    13: (-0.89769, 1.124e-02, -1.6029e-01, 1.8406e-01, -1.5549e-01, 1.0079e-01, -4.5754e-02, 1.2863e-02, -1.957e-03, 1.2201e-04),
    14: (-7.3697, 4.4025e-02, -7.0526e-02, 2.8455e-02, -7.6722e-03, 3.1266e-03, -1.0671e-03, 1.9936e-04, -1.857e-05, 6.8467e-07),
    15: (3.2015, -1.443e-01, 4.9215e-02, -1.1498e-02, 4.308e-03, -1.2888e-03, 2.2178e-04, -2.145e-05, 1.0987e-06, -2.3306e-08),
    16: (-9.5797, -9.2093e-02, 4.2269e-02, -1.3875e-02, 3.2825e-03, -5.535e-04, 6.2796e-05, -4.4356e-06, 1.7327e-07, -2.823e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
