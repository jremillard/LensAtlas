"""US10935757B2/embodiment-2: miniature camera lens, 6 elements, 4.234 mm, f/2.18. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.234 / 2.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.917, 0.54, (1.545, 55.93)),
    (41.544, 0.037, None),
    (5.789, 0.23, (1.671, 19.243)),
    (3.1, 0.34, None),  # 5
    (-8.553, 0.23, (1.893, 20.362)),
    (-19.987, 0.128, None),
    (10.279, 0.505, (1.535, 56.093)),
    (14.029, 0.494, None),
    (23.284, 0.586, (1.713, 53.867)),  # 10
    (-2.76, 1.005, None),
    (-1.704, 0.26, (1.535, 56.093)),
    (7.549, 0.115, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.058709, -4.042e-03, -1.5129e-03, -2.7674e-02, 1.5383e-02, 3.1775e-04, -9.8628e-03, 0.0),
    3: (0.0, 3.0023e-03, -3.3873e-02, 2.6413e-04, -2.8354e-03, 1.1868e-03, 8.6327e-04, -3.2509e-03),
    4: (9.0278, -3.4201e-03, -1.3846e-02, 1.05e-02, 6.7169e-03, 8.2228e-04, -5.7107e-04, -9.6313e-04),
    5: (1.2071, -1.3025e-02, -1.092e-02, 3.333e-03, 3.0292e-03, -6.8027e-04, -1.2793e-03, -2.1485e-03),
    6: (-18.751, -1.2946e-02, -2.3753e-02, 4.2495e-04, 7.9711e-04, -8.4163e-04, 4.2506e-04, 9.7202e-04),
    7: (137.21, -1.5906e-02, 2.228e-02, 3.809e-03, 3.4052e-04, 7.0922e-04, 4.2633e-04, 5.788e-04),
    8: (-378.05, -1.0403e-01, 4.5053e-02, -1.697e-03, -1.2095e-03, 9.9424e-04, -3.4534e-05, -3.1862e-04),
    9: (-388.18, -1.0366e-01, 1.6026e-02, -8.5733e-03, 3.6033e-03, -6.1182e-04, -2.57e-05, 1.092e-04),
    10: (113.75, -1.4531e-02, -1.3246e-03, -1.74e-03, 2.9556e-04, -1.9435e-05, 1.885e-06, 5.8568e-07),
    11: (-0.35907, 2.7172e-02, 2.2227e-03, -1.5967e-03, 1.7407e-04, 2.2409e-05, -5.385e-06, 2.104e-07),
    12: (-3.4828, -3.537e-02, 6.3416e-03, 3.1489e-04, -8.1942e-05, -5.2808e-06, 1.1899e-06, -3.9062e-08),
    13: (4.6861, -3.0331e-02, 3.4145e-03, -2.8746e-04, 1.2954e-06, 1.5296e-07, 0.0, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
