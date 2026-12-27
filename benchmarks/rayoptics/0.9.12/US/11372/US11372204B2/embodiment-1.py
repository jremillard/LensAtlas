"""US11372204B2/embodiment-1: miniature camera lens, 6 elements, 6.63 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 6.63 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.707, None),  # 1
    (1.671, 1.279, (1.534, 55.9)),
    (-9.604, 0.049, None),
    (-106.021, 0.22, (1.669, 19.4)),
    (5.472, 0.158, None),  # 5
    (0.0, 0.193, None),  # 6: stop
    (-79.152, 0.23, (1.639, 23.5)),
    (3.367, 0.379, None),
    (90.807, 0.367, (1.669, 19.4)),
    (-5.475, 0.04, None),  # 10
    (-5.35, 0.24, (1.544, 56)),
    (25.958, 1.201, None),
    (-3.702, 0.759, (1.534, 55.9)),
    (-11.672, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.095976, -2.088e-03, 2.236e-03, -5.6157e-03, 3.7027e-03, -9.2465e-04, 0.0, 0.0),
    3: (45.723, 4.8383e-04, 1.122e-02, 2.5394e-02, -2.9837e-02, 9.3093e-03, 0.0, 0.0),
    4: (76.911, 2.3621e-02, -8.7601e-04, 3.1804e-02, -3.2826e-02, -4.5565e-03, 8.4482e-03, 0.0),
    5: (13.559, 6.445e-02, 4.2091e-03, 7.735e-02, -1.6094e-01, 1.168e-01, -3.6666e-02, 0.0),
    7: (90.0, -1.5266e-02, 2.373e-01, -4.7833e-01, 1.0421e+00, -1.6555e+00, 1.4811e+00, -5.4326e-01),
    8: (-11.225, -7.8648e-02, 2.1114e-01, -2.4837e-01, 8.2362e-02, 8.1001e-02, 0.0, 0.0),
    9: (90.0, -1.2158e-01, -2.7692e-01, 4.8079e-01, -1.0176e+00, 7.514e-01, 0.0, 0.0),
    10: (-73.492, -2.1685e-01, -3.6484e-02, 5.6277e-01, -2.7062e+00, 5.2303e+00, -4.5224e+00, 1.4848e+00),
    11: (24.205, -2.9561e-01, 6.3739e-01, -5.0677e-01, -1.5125e+00, 4.5244e+00, -4.4195e+00, 1.4989e+00),
    12: (-77.575, -1.4697e-01, 4.7999e-01, -7.0824e-01, 6.8772e-01, -4.5195e-01, 1.7066e-01, -2.7002e-02),
    13: (-19.857, -1.1008e-01, 8.2713e-02, -3.4932e-02, 1.2468e-02, -3.2248e-03, 4.6947e-04, -2.8044e-05),
    14: (-19.568, -9.7506e-02, 3.5967e-02, -4.8333e-03, -2.2177e-03, 1.1749e-03, -2.0384e-04, 1.2439e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
