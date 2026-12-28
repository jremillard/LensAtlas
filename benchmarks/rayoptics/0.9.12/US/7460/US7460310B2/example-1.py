"""US7460310B2/example-1: camera lens, 7 elements, 7.93 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.93 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.423, 1.55, (1.883, 40.8)),  # 1
    (6.314, 1.85, None),
    (10.326, 2.0, (1.84666, 23.9)),
    (28.197, 17.54, None),
    (0.0, -0.5, None),  # 5: stop
    (5.33, 2.5, (1.80447, 40.9)),
    (222.954, 0.6, (1.72825, 28.5)),
    (4.325, 0.85, None),
    (12.141, 0.55, (1.76182, 26.5)),
    (7.382, 1.85, (1.63854, 55.4)),  # 10
    (-30.79, 7.04, None),
    (18.849, 1.75, (1.48749, 70.2)),
    (-144.718, 5.25, None),
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 0.494894, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-16.303, 1.86896e-06, -2.36716e-07, 1.22911e-08, -9.31092e-11),
    2: (-1.0487, 2.13256e-04, 3.10874e-07, 1.71783e-08, 3.75653e-10),
    6: (-0.292226, -2.16462e-05, 1.48039e-07, 2.80255e-09, 0.0),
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
