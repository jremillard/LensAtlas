"""US10197773B2/embodiment-2: miniature camera lens, 7 elements, 4.69 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.69 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.33842, 0.661, (1.544, 55.9)),  # 1
    (10.7508, 0.04, None),
    (0.0, 0.016, None),  # 3: stop
    (7.4457, 0.24, (1.64, 23.3)),
    (4.3916, 0.445, None),  # 5
    (-21.7109, 0.381, (1.544, 55.9)),
    (5361.4162, 0.147, None),
    (5.575, 0.529, (1.544, 55.9)),
    (-16.1758, 0.515, None),
    (-1.28434, 0.3, (1.65, 21.4)),  # 10
    (-1.83118, 0.035, None),
    (4.4755, 1.15, (1.544, 55.9)),
    (-1.76393, 0.325, None),
    (-3.3933, 0.42, (1.544, 55.9)),
    (1.81978, 0.7, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.272, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.980773, -2.18593e-03, -1.5407e-02, 3.05338e-02, -3.36226e-02, 1.79152e-02, -4.00474e-03),
    2: (-19.2188, -6.46057e-02, 7.63918e-02, -4.29638e-02, -2.10201e-03, 1.22516e-02, -3.93519e-03),
    4: (8.90606, -1.10653e-01, 1.1345e-01, -6.8013e-02, 8.54602e-03, 1.21194e-02, -4.15964e-03),
    5: (-1.79159, -4.86404e-02, 5.13025e-02, -3.24642e-02, 1.32076e-02, -2.83179e-03, 1.09867e-03),
    6: (0.0, -3.93493e-02, -1.80331e-02, 4.6785e-03, -9.93176e-03, 0.0, 0.0),
    7: (0.0, -9.08185e-02, 1.74613e-02, -1.60883e-02, 1.152e-03, 0.0, 0.0),
    8: (-50.0, -4.85174e-02, -1.3163e-02, 5.98634e-03, -1.00384e-03, -1.22616e-03, 5.23056e-04),
    9: (-19.9836, -2.6606e-02, -3.07938e-02, 6.93109e-03, 7.89597e-04, -3.12044e-04, 1.91696e-05),
    10: (-2.3511, 1.14859e-01, -1.72783e-01, 9.4589e-02, -4.12706e-02, 1.37733e-02, -1.93858e-03),
    11: (-5.56653, 2.33258e-02, -5.37931e-02, 2.74189e-02, -1.10956e-02, 2.94183e-03, -2.89735e-04),
    12: (0.111152, -6.66847e-02, 2.67368e-02, -7.42114e-03, 5.58018e-04, -1.77933e-05, 5.57785e-06),
    13: (-5.90226, -2.36853e-02, -4.13868e-03, 9.41497e-03, -3.69867e-03, 5.80183e-04, -3.25579e-05),
    14: (-3.47383, -5.03202e-02, 7.31438e-03, -1.79551e-04, 3.41602e-06, 1.46128e-06, -3.73207e-07),
    15: (-9.89411, -2.43023e-02, 4.35401e-03, -6.10939e-04, 5.28792e-05, -2.74531e-06, 6.39095e-08),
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
