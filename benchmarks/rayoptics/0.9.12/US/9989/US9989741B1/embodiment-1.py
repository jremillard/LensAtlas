"""US9989741B1/embodiment-1: camera lens, 5 elements, 10.53 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.53 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.343, None),  # 1: stop
    (3.958, 1.49, (1.545, 56.1)),
    (-5.73, 0.104, None),
    (-3.43, 2.377, (1.584, 28.2)),
    (-7.873, 0.05, None),  # 5
    (13.723, 0.4, (1.559, 40.4)),
    (10.186, 0.05, None),
    (2.545, 0.552, (1.584, 28.2)),
    (2.01, 0.477, None),
    (0.0, 0.591, None),  # 10
    (-100.0, 0.656, (1.559, 40.4)),
    (19.758, 1.2, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 3.007, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2545, -1.0387e-03, -1.4429e-03, 1.0048e-03, -9.9951e-04, 4.4144e-04, -9.9501e-05, 8.5526e-06),
    3: (-0.65034, 1.947e-02, -8.6004e-03, 4.307e-04, -1.6681e-03, 1.2011e-03, -2.891e-04, 2.4373e-05),
    4: (-0.39463, 4.1134e-02, -1.4745e-02, 3.7882e-03, -2.5684e-03, 1.2862e-03, -2.7678e-04, 2.2432e-05),
    5: (14.819, 1.6688e-02, 3.4714e-02, -6.1853e-02, 3.8666e-02, -1.216e-02, 1.9567e-03, -1.1734e-04),
    6: (-88.709, -2.0378e-02, 7.302e-02, -6.1694e-02, 1.1359e-02, 5.0385e-03, -2.1406e-03, 2.341e-04),
    7: (-38.493, -8.4735e-02, 1.5768e-01, -1.0555e-01, 1.1223e-02, 1.4908e-02, -6.1146e-03, 7.2483e-04),
    8: (-5.251, -4.7215e-02, 1.0452e-01, -1.0706e-01, 5.6313e-02, -2.0459e-02, 5.4952e-03, -7.8731e-04),
    9: (-2.1585, -8.0495e-03, -1.3551e-02, 3.1165e-02, -3.1009e-02, 1.6205e-02, -4.029e-03, 3.5379e-04),
    11: (90.0, -5.3105e-02, 3.2713e-03, 4.0852e-03, -3.7788e-03, 1.8106e-03, -3.3995e-04, 2.2283e-05),
    12: (-47.773, -4.4832e-02, 5.3987e-03, 7.3496e-04, -1.3094e-03, 5.6814e-04, -1.1743e-04, 9.7695e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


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
