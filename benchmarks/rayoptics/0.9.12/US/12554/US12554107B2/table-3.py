"""US12554107B2/table-3: wide-angle lens, 7 elements, 2.88 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.88 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.208, 1.0, (1.8348, 42.73)),  # 1
    (4.564, 4.996, None),
    (-10.135, 0.672, (1.5923, 68.53)),
    (5.175, 1.035, None),
    (15.923, 2.9, (1.9537, 32.32)),  # 5
    (-15.923, 1.819, None),
    (13.503, 2.167, (1.697, 55.53)),
    (-8.47, -0.055, None),
    (0.0, 0.311, None),  # 9: stop
    (14.391, 3.112, (1.593, 68.53)),  # 10
    (-3.604, 1.333, (1.7612, 26.61)),
    (8.599, 1.144, None),
    (9.826, 2.614, (1.613, 60.61)),
    (-6.251, 0.15, None),
    (0.0, 0.4, (1.517, 64.21)),  # 15
    (0.0, 3.766, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-3.876, -6.58e-04, 8.8e-05, -6.025e-06, 5.725e-07, -1.155e-08),
    14: (-0.786, 3.807e-04, -4.523e-05, 1.425e-05, -1.292e-06, 5.492e-08),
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
