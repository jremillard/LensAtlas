"""US9989741B1/embodiment-10: camera lens, 5 elements, 10.65 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.65 / 2.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.423, None),  # 1: stop
    (3.675, 1.738, (1.545, 56.1)),
    (-4.417, 0.157, None),
    (-2.086, 1.211, (1.584, 28.2)),
    (-10.799, 0.07, None),  # 5
    (4.774, 1.22, (1.661, 20.3)),
    (4.426, 0.543, None),
    (5.909, 0.835, (1.661, 20.3)),
    (96.188, 0.556, None),
    (-10.716, 0.367, (1.639, 23.3)),  # 10
    (10.868, 1.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.705, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.029885, -2.925e-03, -4.8923e-04, 9.0594e-05, -1.2895e-04, 3.2263e-05, -3.4646e-06, 0.0),
    3: (-1.7229, 2.3447e-02, 4.1572e-03, -1.2013e-02, 5.1551e-03, -9.2707e-04, 6.0736e-05, 0.0),
    4: (-2.1608, 8.2888e-02, -3.4271e-02, 5.6926e-03, 2.8687e-04, -1.9116e-04, 1.3504e-05, 0.0),
    5: (-98.287, 7.5736e-02, -5.9608e-02, 2.4307e-02, -3.2935e-03, -4.8759e-04, 1.2656e-04, 0.0),
    6: (-0.82265, 4.1663e-03, -3.0062e-02, 1.3158e-02, -1.8038e-04, -9.664e-04, 1.5847e-04, 0.0),
    7: (2.1198, -5.506e-02, 2.5081e-02, -2.1507e-02, 1.2173e-02, -3.41e-03, 3.7642e-04, 0.0),
    8: (10.128, -1.5226e-02, 1.961e-02, -2.2334e-02, 1.0635e-02, -2.4185e-03, 1.794e-04, 3.6599e-06),
    9: (-99.0, -8.2139e-04, 2.7103e-02, -2.2259e-02, 7.0397e-03, -3.567e-05, -5.0494e-04, 8.1077e-05),
    10: (-36.318, -1.1398e-01, 7.2537e-02, -5.2477e-02, 2.7164e-02, -9.3666e-03, 1.894e-03, -1.7175e-04),
    11: (20.512, -9.4007e-02, 5.5681e-02, -3.553e-02, 1.7019e-02, -5.3297e-03, 9.5214e-04, -7.2538e-05),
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
