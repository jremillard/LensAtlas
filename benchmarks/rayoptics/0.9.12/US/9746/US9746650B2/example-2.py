"""US9746650B2/example-2: camera lens, 18 elements, 17.5 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 17.5 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.77155, 1.81, (1.92286, 18.9)),  # 1
    (53.10639, 5.5, (1.755, 52.32)),
    (110.48687, 0.1, None),
    (49.47665, 6.5, (1.755, 52.32)),
    (166.22242, 0.8, None),  # 5
    (182.33261, 2.0, (1.85135, 40.1)),
    (13.3443, 8.25, None),
    (-50.15599, 1.01, (1.755, 52.32)),
    (20.7198, 4.429, (1.92286, 18.9)),
    (148.70042, 0.1, None),  # 10
    (45.09775, 5.061, (1.741, 52.64)),
    (-682.75037, 2.5, None),
    (-23.22731, 1.0, (1.83481, 42.72)),
    (-37.28721, 16.915, None),
    (27.63063, 6.0, (1.68893, 31.16)),  # 15
    (-53.66847, 2.0, None),
    (0.0, 3.6, None),  # 17: stop
    (161.71665, 1.01, (1.92286, 18.9)),
    (20.47699, 5.962, (1.497, 81.54)),
    (-23.8736, 1.0, None),  # 20
    (-34.00409, 3.51, (1.8061, 33.27)),
    (-16.25557, 0.8, (1.6134, 44.27)),
    (39.33211, 3.11, None),
    (20.90754, 5.36, (1.59271, 66.97)),
    (-33.47861, 2.0, None),  # 25
    (47.26119, 0.8, (1.6516, 58.55)),
    (18.85026, 3.5, None),
    (-48.5475, 0.81, (1.8, 29.84)),
    (143.34524, 2.2, (1.497, 81.54)),
    (-71.64293, 3.083, None),  # 30
    (174.02299, 4.0, (1.95906, 17.47)),
    (-78.09992, 18.152, None),
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 0.519, None),  # 35
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    6: (0.0, -1.9620653e-05, 3.1383293e-06, -1.0219252e-07, -6.8961155e-09, 2.2948859e-10, 1.4121463e-11, 3.5275757e-13, -1.5356971e-14, -2.4312443e-15),
    7: (-1.12914394, -9.6545431e-06, 2.0065424e-05, -4.5289255e-06, 5.5236802e-07, -1.7493159e-08, -2.1891943e-09, 8.8333348e-11, 1.1349856e-11, 9.4448552e-14),
    15: (0.0, 5.4986393e-06, -6.4084522e-06, 1.166443e-06, -6.886262e-08, -1.6194088e-09, 3.0402613e-10, -1.0010587e-11, 1.752449e-12, -1.030085e-13),
    16: (0.0, 2.5821628e-05, -4.5939788e-06, 8.0766362e-07, -2.4623593e-08, -4.863439e-09, 3.2260967e-10, 1.7828829e-11, -7.83858e-13, -2.9050457e-14),
    24: (0.0, -2.3576847e-05, -1.7131604e-07, -1.6285813e-07, 3.6801875e-08, -7.8661933e-10, -3.4203485e-10, 8.9192949e-14, 3.328505e-12, 1.3292463e-13),
    25: (0.0, 2.1859445e-05, -5.8470454e-06, 8.9178132e-07, -1.7829465e-08, -5.2497097e-09, -1.5296509e-10, 3.816222e-11, 2.4547345e-12, 6.0048694e-14),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
