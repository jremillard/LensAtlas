"""US9277152B2/embodiment-1: miniature camera lens, 6 elements, 3.83 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.83 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.207, None),  # 1: stop
    (1.582, 0.428, (1.544, 55.9)),
    (2.582, 0.1, None),
    (1.421, 0.294, (1.535, 56.3)),
    (1.969, 0.31, None),  # 5
    (-5.971, 0.407, (1.65, 21.4)),
    (-8.334, 0.124, None),
    (-4.244, 0.326, (1.65, 21.4)),
    (-16.175, 0.163, None),
    (2.264, 0.32, (1.544, 55.9)),  # 10
    (1.762, 0.08, None),
    (1.382, 0.846, (1.535, 55.7)),
    (1.905, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.565, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.9509, 9.5041e-02, 1.2142e-01, -4.4268e-01, 5.7202e-01, -3.0451e-01, 0.0, 0.0),
    3: (-1.3297, -4.368e-01, 1.0543e+00, -1.9294e+00, 1.9602e+00, -8.7636e-01, 0.0, 0.0),
    4: (-0.26609, -5.4993e-01, 9.8743e-01, -1.6509e+00, 1.7333e+00, -1.0201e+00, 1.9115e-01, 0.0),
    5: (2.8107, -3.0423e-01, 2.7712e-02, 2.0176e-01, -7.4778e-01, 6.6906e-01, -1.8951e-01, 0.0),
    6: (-6.2127, -2.3644e-01, -2.2746e-02, 2.0645e-01, 6.9503e-02, -1.5057e-01, 8.4938e-02, 0.0),
    7: (-6.3205, -2.0486e-01, 2.5717e-02, 2.7517e-01, -1.2603e-01, -3.402e-02, 6.4413e-02, 0.0),
    8: (-55.881, -8.8174e-02, 5.105e-02, 3.7529e-01, -7.8986e-01, 6.1918e-01, -1.9165e-01, 0.0),
    9: (-10.0, -9.9464e-02, 2.716e-01, -2.3245e-01, 1.1142e-01, -3.4357e-02, 5.1992e-03, 0.0),
    10: (-8.4309, 3.8776e-02, -2.0945e-01, 1.5818e-01, -4.5554e-02, -8.4776e-03, 4.8791e-03, 0.0),
    11: (-10.0, 9.0914e-02, -3.0333e-01, 2.9593e-01, -1.7384e-01, 6.0392e-02, -1.1509e-02, 8.8304e-04),
    12: (-6.8383, -1.4784e-01, 3.0879e-02, 1.759e-02, -1.0432e-02, 2.2159e-03, -2.0971e-04, 6.6879e-06),
    13: (-0.82011, -2.0225e-01, 9.9233e-02, -4.226e-02, 1.2919e-02, -2.431e-03, 2.4782e-04, -1.0503e-05),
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
