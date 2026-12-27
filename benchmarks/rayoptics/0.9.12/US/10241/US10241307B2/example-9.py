"""US10241307B2/example-9: telephoto lens, 19 elements, 391.96 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 391.96 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (177.711, 10.0, (1.48749, 70.23)),  # 1
    (793.26, 2.0, None),
    (78.98, 16.43, (1.497, 81.54)),
    (299.016, 0.6, (1.594, 37)),
    (179.309, 50.95, None),  # 5
    (97.48, 3.2, (1.883, 40.76)),
    (46.776, 11.0, (1.43875, 94.66)),
    (180.78, 0.49, None),
    (58.028, 9.8, (1.43875, 94.66)),
    (-139.658, 2.9, (1.7725, 49.6)),  # 10
    (94.709, 24.89, None),
    (141.605, 7.8, (1.71736, 29.52)),
    (-56.955, 2.0, (1.91082, 35.25)),
    (-319.657, 6.32, None),
    (0.0, 21.38, None),  # 15: stop
    (82.322, 2.1, (1.8081, 22.76)),
    (1055.833, 0.8, (1.713, 53.87)),
    (27.027, 25.46, None),
    (32.29, 5.4, (1.43875, 94.66)),
    (-136.369, 3.91, None),  # 20
    (73.473, 2.45, (1.92286, 20.88)),
    (-303.723, 0.9, (1.618, 63.4)),
    (17.128, 3.92, None),
    (-30.056, 0.9, (1.6968, 55.53)),
    (3912.663, 3.31, None),  # 25
    (38.071, 5.66, (1.74951, 35.33)),
    (-35.888, 1.8, (1.92286, 20.88)),
    (99.292, 0.3, None),
    (57.696, 8.63, (1.69895, 30.13)),
    (-21.8, 2.3, (1.92286, 20.88)),  # 30
    (-41.571, 32.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.72668e-09, -4.53214e-13, -1.03931e-16),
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
