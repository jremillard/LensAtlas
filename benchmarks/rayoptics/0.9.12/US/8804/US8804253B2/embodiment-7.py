"""US8804253B2/embodiment-7: miniature camera lens, 5 elements, 4.25 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.25 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.185, None),  # 1: stop
    (1.57649, 0.51, (1.569, 71.3)),
    (5.9298, 0.094, None),
    (29.4118, 0.275, (1.634, 23.8)),
    (4.7138, 0.141, None),  # 5
    (1.97146, 0.275, (1.544, 55.9)),
    (1.96438, 0.711, None),
    (18.5156, 0.535, (1.544, 55.9)),
    (-3.4784, 0.395, None),
    (-30.9182, 0.678, (1.535, 56.3)),  # 10
    (2.28011, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.421, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.588792, -8.7687e-03, -1.81272e-02, -4.06312e-02, 2.52073e-02, -3.45227e-02, 0.0),
    3: (-1.0, -3.09057e-02, -1.02633e-01, -2.85102e-02, 1.25571e-01, -8.29946e-02, 0.0),
    4: (-15.0, 1.78065e-01, -1.911e-01, 1.91969e-01, -5.68565e-02, -3.89833e-03, 0.0),
    5: (-1.0, 1.29906e-01, 4.34846e-02, 2.37611e-02, 2.50184e-02, -1.46225e-02, 0.0),
    6: (-1.5022, -2.55361e-01, 1.93404e-01, -1.71055e-01, 1.92814e-01, -3.90348e-02, 0.0),
    7: (-4.9295, -1.2911e-01, 3.32451e-02, 3.93013e-02, -3.00141e-02, 3.66262e-02, 1.37904e-04),
    8: (-1.0, 3.82694e-03, 2.12856e-02, -1.01102e-01, 1.10067e-01, -5.83205e-02, 1.15645e-02),
    9: (-4.4184, 6.14128e-03, -1.07511e-02, 4.54042e-03, 6.27125e-03, -3.35996e-03, 3.13978e-04),
    10: (-1.0, -1.69575e-01, 1.18945e-02, 1.99962e-02, -3.68653e-03, 6.33162e-04, -2.47705e-04),
    11: (-0.960473, -1.62918e-01, 6.09555e-02, -2.11131e-02, 4.96811e-03, -6.84575e-04, 4.00487e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
