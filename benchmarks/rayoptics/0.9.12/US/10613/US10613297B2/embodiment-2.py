"""US10613297B2/embodiment-2: miniature camera lens, 6 elements, 4.18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.18 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.27, 0.516, (1.545, 56.1)),  # 1
    (6.604, 0.05, None),
    (0.0, 0.1, None),  # 3: stop
    (5.409, 0.258, (1.671, 19.5)),
    (5.53, 0.352, None),  # 5
    (63.633, 0.5, (1.66, 20.4)),
    (6.41, 0.129, None),
    (-12.126, 1.298, (1.545, 56.1)),
    (-1.41, 0.05, None),
    (7.615, 0.679, (1.614, 26)),  # 10
    (2.672, 1.02, None),
    (-45.635, 0.424, (1.534, 55.9)),
    (2.812, 0.3, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.202, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.020676, -2.677e-03, 1.4152e-02, -2.2741e-02, 1.7112e-02, -8.1587e-03, -2.0895e-08, 0.0),
    2: (16.073, -7.8133e-02, 1.3753e-02, 1.1903e-01, -2.0192e-01, 1.235e-01, -2.7943e-02, -5.9068e-10),
    4: (22.567, -1.6972e-01, 1.2861e-01, 5.2489e-02, -1.7997e-01, 1.2918e-01, -3.6304e-02, 0.0),
    5: (-90.0, -7.4081e-02, 5.8558e-02, 6.7284e-02, -7.6533e-02, -5.636e-03, 1.5544e-02, 0.0),
    6: (83.881, -1.4591e-01, -8.1054e-02, 4.247e-01, -8.5947e-01, 8.8093e-01, -4.5463e-01, 6.7806e-02),
    7: (-90.0, -4.4837e-02, -5.7352e-02, 1.251e-01, -9.9924e-02, 4.0286e-02, -9.0116e-03, 9.3719e-04),
    8: (2.6067, 1.0711e-02, -7.1073e-02, 1.0041e-01, -6.1429e-02, 1.7429e-02, -1.8128e-03, 0.0),
    9: (-0.66215, -3.4523e-02, 1.2361e-01, -1.2591e-01, 5.8791e-02, -1.1538e-02, -5.014e-04, 3.9015e-04),
    10: (6.7773, -1.6904e-01, 1.8281e-01, -1.3172e-01, 5.1313e-02, -1.0932e-02, 9.9122e-04, 0.0),
    11: (-0.84554, -1.8231e-01, 1.2546e-01, -5.9528e-02, 1.7237e-02, -3.0592e-03, 3.0687e-04, -1.3013e-05),
    12: (-6.4215, -1.5896e-01, 4.5899e-02, -1.0873e-03, -9.3741e-04, -3.871e-04, 1.5026e-04, -1.2492e-05),
    13: (-0.46347, -1.2421e-01, 5.009e-02, -1.5688e-02, 3.2669e-03, -4.2747e-04, 3.1148e-05, -9.5187e-07),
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
