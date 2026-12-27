"""US9733453B2/embodiment-5: miniature camera lens, 6 elements, 4.97 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.97 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.226, 0.742, (1.544, 55.9)),  # 1
    (-47.506, 0.045, None),
    (0.0, 0.005, None),  # 3: stop
    (4.06, 0.24, (1.64, 23.3)),
    (2.03, 0.431, None),  # 5
    (-13.781, 0.578, (1.544, 55.9)),
    (-13.542, 0.207, None),
    (3.286, 0.566, (1.544, 55.9)),
    (6.296, 0.78, None),
    (-1.178, 0.343, (1.544, 55.9)),  # 10
    (-1.495, 0.05, None),
    (1.771, 1.0, (1.535, 55.7)),
    (1.579, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.503, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.16402, 9.5428e-04, -1.0219e-03, -1.3766e-03, -1.8517e-04, -7.7639e-05, -1.4092e-04, 0.0),
    2: (-30.0, -2.2801e-02, 2.9509e-02, -2.9179e-02, 1.5792e-02, -4.7484e-03, 4.8414e-04, 0.0),
    4: (1.5488, -9.2921e-02, 4.8227e-02, -6.8103e-03, -1.4091e-02, 1.7909e-02, -6.2772e-03, 0.0),
    5: (-4.2139, -1.4123e-02, 4.4715e-04, 2.1494e-02, -1.99e-02, 1.0996e-02, -4.5826e-04, 0.0),
    6: (-0.7117, -5.7866e-03, -3.7558e-02, 3.9278e-02, -4.8715e-02, 2.5683e-02, 0.0, 0.0),
    7: (-27.178, -8.0415e-02, 9.2025e-03, -4.758e-03, -4.0579e-04, 2.5045e-03, 0.0, 0.0),
    8: (-0.91389, -7.12e-02, -4.8038e-03, -2.0006e-03, -2.06e-04, 2.587e-05, 1.187e-03, -4.3122e-04),
    9: (-1.0, 5.0665e-03, -2.2094e-02, 2.9198e-03, 1.7775e-03, -8.8184e-04, 9.2243e-05, 0.0),
    10: (-6.4643, -3.0145e-02, -1.2112e-02, 1.735e-02, -4.2115e-03, -1.1857e-04, 6.8234e-05, 2.5848e-06),
    11: (-0.53265, 5.6319e-02, -1.8302e-02, 5.6458e-03, 1.3468e-03, -2.0054e-04, -1.2703e-04, 2.1612e-05),
    12: (-11.635, -7.413e-02, 3.1626e-02, -1.3034e-02, 3.7959e-03, -6.7686e-04, 6.7579e-05, -2.9429e-06),
    13: (-5.2026, -3.6333e-02, 1.1204e-02, -2.9103e-03, 4.9163e-04, -5.2524e-05, 3.1855e-06, -8.3228e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
