"""US10288845B2/embodiment-8: camera lens, 5 elements, 12.02 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 12.02 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.118, 2.447, (1.545, 56)),  # 1
    (-17.338, 0.02, None),
    (0.0, 0.096, None),  # 3: stop
    (-5.941, 0.469, (1.639, 23.3)),
    (12.268, 0.285, None),  # 5
    (8.925, 0.654, (1.544, 56)),
    (8.514, 0.7, None),
    (17.686, 0.357, (1.544, 56)),
    (3.704, 0.088, None),
    (3.024, 0.473, (1.66, 20.4)),  # 10
    (5.303, 0.509, None),
    (0.0, 1.351, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 3.509, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.22805, -2.1759e-03, 1.1582e-03, -8.0724e-04, 2.5241e-04, -4.8519e-05, 4.8038e-06, -1.8695e-07),
    2: (-42.129, -4.1099e-02, 7.2897e-02, -5.641e-02, 2.4265e-02, -6.0008e-03, 8.0195e-04, -4.4915e-05),
    4: (-55.991, -2.9294e-02, 9.0755e-02, -7.3614e-02, 3.2535e-02, -8.1845e-03, 1.1018e-03, -6.179e-05),
    5: (54.1, 4.8671e-02, -3.7416e-02, 7.8475e-02, -7.7424e-02, 3.9572e-02, -9.9573e-03, 9.4771e-04),
    6: (27.844, 1.059e-02, -3.9419e-02, 6.6101e-02, -5.6024e-02, 2.6178e-02, -6.0835e-03, 5.1095e-04),
    7: (21.514, 1.4863e-02, -4.1448e-02, 2.4269e-02, -1.6405e-02, 9.2486e-03, -2.9626e-03, 3.6827e-04),
    8: (-58.887, 7.3739e-02, -5.2504e-02, -1.1048e-01, 1.2973e-01, -7.2776e-02, 2.1744e-02, -2.6333e-03),
    9: (-99.0, 1.4606e-01, -6.6229e-02, -1.3132e-01, 1.631e-01, -8.5846e-02, 2.3013e-02, -2.5294e-03),
    10: (-41.14, -4.6721e-03, 2.8891e-02, -7.2926e-02, 8.1012e-02, -4.51e-02, 1.2573e-02, -1.4021e-03),
    11: (-24.76, -7.3756e-02, 6.0096e-02, -6.1936e-02, 5.6112e-02, -2.8133e-02, 7.0181e-03, -6.9344e-04),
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
