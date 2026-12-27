"""US10564405B2/embodiment-1: camera lens, 7 elements, 1.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.19 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.716, 0.8, (1.835, 42.72)),  # 1
    (3.89, 1.66, None),
    (50.0, 0.6, (1.74, 59.1)),
    (2.7, 2.39, None),
    (-4.1, 1.6, (1.804, 46.5)),  # 5
    (-7.476, 0.29, None),
    (3.721, 1.27, (1.805, 40.9)),
    (-9.715, 0.76, None),
    (0.0, 0.7, None),  # 9: stop
    (4.631, 0.95, (1.773, 49.62)),  # 10
    (-2.6, 0.3, (1.923, 20.88)),
    (3.875, 0.15, None),
    (3.919, 1.08, (1.74, 59.1)),
    (-5.307, 0.62, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.737195e-02, -1.990643e-03, 9.325857e-05, -1.579806e-06),
    4: (-1.0, 2.519815e-02, 5.374012e-03, -1.35876e-03, 6.76766e-05),
    7: (0.0, 5.240657e-04, -7.662172e-05, -1.92098e-05, 0.0),
    8: (0.0, 6.900172e-03, -9.121338e-04, 9.508714e-05, 0.0),
    13: (0.0, -1.14327e-02, 3.426939e-03, -3.52636e-04, 0.0),
    14: (0.0, 6.725823e-03, 1.116064e-03, 1.937055e-04, 0.0),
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
