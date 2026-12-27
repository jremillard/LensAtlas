"""US10627600B2/embodiment-7: wide-angle lens, 7 elements, 4.71 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.71 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.448, 0.28, (1.545, 56.1)),  # 1
    (8.001, -0.025, None),
    (0.0, 0.234, None),  # 3: stop
    (8.325, 0.942, (1.544, 56)),
    (-3.545, 0.01, None),  # 5
    (5.21, 0.286, (1.65, 21.8)),
    (2.599, 0.805, None),
    (-193.803, 0.301, (1.669, 19.5)),
    (11.087, 0.15, None),
    (-5.51, 0.768, (1.544, 56)),  # 10
    (-1.601, 0.01, None),
    (13.745, 0.822, (1.544, 56)),
    (5.718, 0.858, None),
    (4.316, 0.33, (1.544, 56)),
    (1.63, 0.6, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.742, -3.1324e-02, -1.2501e-02, -8.2092e-03, 7.2927e-03, -1.1603e-03, 0.0, 0.0),
    2: (-68.918, -3.663e-02, -3.2419e-02, 2.0039e-02, -4.0548e-03, 4.6225e-04, 0.0, 0.0),
    4: (26.373, -1.354e-02, -1.4956e-02, 1.4499e-02, -4.2798e-03, -7.0488e-06, 0.0, 0.0),
    5: (-27.407, -4.6005e-02, 1.1695e-02, -5.2336e-03, 1.0568e-03, -1.3026e-04, 0.0, 0.0),
    6: (2.9202, -6.5938e-02, 1.4894e-02, -9.8465e-03, 3.1072e-03, -1.7496e-04, 0.0, 0.0),
    7: (0.16592, -9.5563e-02, 5.0817e-02, -3.4387e-02, 1.3711e-02, -3.0278e-03, 2.6983e-04, 0.0),
    8: (-83.271, -5.2837e-02, -1.3095e-02, 8.3805e-03, 2.3943e-03, -3.4608e-03, 6.7344e-04, 0.0),
    9: (2.4164, -9.0692e-02, 2.596e-02, -5.3248e-03, 3.0253e-04, -2.5886e-04, 7.423e-05, 0.0),
    10: (1.6336, -1.0895e-01, 1.4275e-01, -8.5528e-02, 2.8143e-02, -4.9242e-03, 4.0074e-04, -9.601e-06),
    11: (-1.0365, 4.9431e-02, -2.4596e-02, 1.8198e-02, -1.1112e-02, 3.7876e-03, -6.1951e-04, 3.8811e-05),
    12: (-78.169, 9.2778e-02, -6.5948e-02, 2.585e-02, -7.2189e-03, 1.3099e-03, -1.3701e-04, 6.1474e-06),
    13: (1.3642, 1.7363e-02, -1.1825e-02, 2.2607e-03, -2.4625e-04, 1.4657e-05, -3.6984e-07, 4.6708e-10),
    14: (-6.1232, -9.4956e-02, 1.8371e-02, -1.6338e-03, 7.2682e-05, -1.1893e-06, -1.4753e-08, 4.7931e-10),
    15: (-4.1755, -5.4162e-02, 1.2404e-02, -1.9748e-03, 2.044e-04, -1.26e-05, 4.1742e-07, -5.7256e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
