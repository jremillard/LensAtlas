"""US10241307B2/example-8: telephoto lens, 19 elements, 391.98 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 391.98 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (258.546, 10.0, (1.48749, 70.23)),  # 1
    (-1406.852, 2.0, None),
    (80.992, 17.0, (1.497, 81.54)),
    (837.994, 0.7, (1.6, 41)),
    (225.921, 53.21, None),  # 5
    (124.468, 3.2, (1.83481, 42.73)),
    (44.039, 11.0, (1.43875, 94.66)),
    (147.154, 0.4, None),
    (53.474, 9.8, (1.43875, 94.66)),
    (-114.559, 2.9, (1.7725, 49.6)),  # 10
    (115.702, 25.05, None),
    (107.147, 7.8, (1.71736, 29.52)),
    (-77.114, 2.0, (1.91082, 35.25)),
    (-665.155, 3.33, None),
    (0.0, 21.25, None),  # 15: stop
    (278.186, 2.1, (1.8081, 22.76)),
    (-100.028, 0.8, (1.713, 53.87)),
    (32.155, 23.21, None),
    (39.029, 5.4, (1.43875, 94.66)),
    (-97.053, 3.91, None),  # 20
    (43.671, 2.45, (1.92286, 20.88)),
    (158.301, 0.9, (1.618, 63.4)),
    (17.805, 3.92, None),
    (-43.778, 0.9, (1.6968, 55.53)),
    (84.322, 3.31, None),  # 25
    (37.705, 8.04, (1.74951, 35.33)),
    (-35.693, 1.8, (1.92286, 20.88)),
    (63.424, 0.3, None),
    (41.873, 8.63, (1.74077, 27.79)),
    (-23.209, 2.3, (1.92286, 20.88)),  # 30
    (-60.07, 32.98, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.35194e-09, -6.5969e-13, -2.29181e-17),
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
