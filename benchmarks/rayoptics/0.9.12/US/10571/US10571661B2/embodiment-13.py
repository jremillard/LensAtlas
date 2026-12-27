"""US10571661B2/embodiment-13: miniature camera lens, 8 elements, 4.96 mm, f/1.39. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.96 / 1.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.547, None),  # 1: stop
    (2.446, 0.897, (1.535, 55.8)),
    (4.691, 0.072, None),
    (3.395, 0.2, (1.66, 20.4)),
    (2.597, 0.214, None),  # 5
    (2.855, 0.535, (1.544, 56)),
    (7.53, 0.057, None),
    (0.0, 0.418, None),
    (-115.559, 0.372, (1.66, 20.4)),
    (13.126, 0.134, None),  # 10
    (-5.593, 0.581, (1.544, 56)),
    (-2.14, 0.056, None),
    (5.706, 0.484, (1.639, 23.5)),
    (4.597, 0.651, None),
    (3.036, 0.425, (1.535, 55.8)),  # 15
    (1.658, 0.328, None),
    (-24.87, 0.5, (1.535, 55.8)),
    (-299.471, 0.25, None),
    (0.0, 0.19, (1.517, 64.2)),
    (0.0, 0.148, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.10945, 1.4287e-03, -2.8614e-03, -6.6898e-04, 1.2461e-03, -7.7013e-04, 1.0669e-04, 0.0, 0.0, 0.0),
    3: (-1.0561, -1.0312e-02, -3.9103e-02, 2.2185e-02, -5.3361e-03, 4.6294e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-33.831, 3.4384e-02, -9.9611e-02, 8.3065e-02, -3.2881e-02, 7.0643e-03, -6.405e-04, 0.0, 0.0, 0.0),
    5: (-11.974, 3.2438e-03, -2.5075e-02, 2.5946e-02, -5.2001e-03, -1.3625e-03, 5.6365e-04, 0.0, 0.0, 0.0),
    6: (-7.6708, 1.1063e-02, -7.4225e-03, -3.3831e-03, 4.3835e-03, -2.4311e-03, 5.1549e-04, 0.0, 0.0, 0.0),
    7: (9.4532, -1.3664e-02, 3.6719e-03, -1.4047e-02, 8.4231e-03, -3.0067e-03, 4.2951e-04, 0.0, 0.0, 0.0),
    9: (-90.0, -8.1596e-02, 3.6332e-02, -5.698e-02, 4.0396e-02, -1.0501e-02, -3.5338e-04, 3.8684e-04, 0.0, 0.0),
    10: (51.885, -1.531e-01, 2.5493e-01, -3.2282e-01, 2.1508e-01, -7.6516e-02, 1.3636e-02, -9.459e-04, -1.0182e-06, 0.0),
    11: (9.3261, -1.2662e-01, 4.1664e-01, -5.3134e-01, 3.7202e-01, -1.5372e-01, 3.7755e-02, -5.2127e-03, 3.2041e-04, 0.0),
    12: (-1.1112, 7.2869e-02, -6.5701e-02, 3.6398e-02, -1.1207e-02, 1.4547e-03, 7.8266e-05, -2.7057e-05, 0.0, 0.0),
    13: (1.4104, 1.0282e-01, -1.6673e-01, 1.1659e-01, -5.5997e-02, 1.7962e-02, -3.7406e-03, 4.5628e-04, -2.4215e-05, 0.0),
    14: (-5.4455, 3.4953e-02, -5.3413e-02, 2.3595e-02, -6.6379e-03, 1.1459e-03, -1.0549e-04, 3.9184e-06, 0.0, 0.0),
    15: (-9.2287, -1.3299e-01, 5.533e-02, -3.0776e-02, 1.3296e-02, -3.4432e-03, 5.3473e-04, -4.9282e-05, 2.4899e-06, -5.3142e-08),
    16: (-4.5896, -9.5422e-02, 4.3221e-02, -1.8071e-02, 5.3414e-03, -9.9563e-04, 1.1505e-04, -8.0684e-06, 3.1694e-07, -5.3772e-09),
    17: (-90.0, -1.2459e-02, 8.6885e-03, -3.6215e-03, 8.2781e-04, -1.0822e-04, 8.2471e-06, -3.5809e-07, 8.1113e-09, -7.3741e-11),
    18: (58.557, 3.1037e-03, -5.6622e-03, 3.0212e-03, -8.7741e-04, 1.4427e-04, -1.3809e-05, 7.6308e-07, -2.2572e-08, 2.7652e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
