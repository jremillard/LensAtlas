"""US10564405B2/embodiment-3: camera lens, 7 elements, 1.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.815, 1.0, (1.835, 42.72)),  # 1
    (6.446, 2.76, None),
    (83.0, 0.75, (1.74, 49.1)),
    (4.5, 3.68, None),
    (-6.802, 3.28, (1.818, 24.2)),  # 5
    (-8.401, 0.25, None),
    (11.188, 3.23, (1.805, 40.9)),
    (-8.05, 1.24, None),
    (0.0, 1.0, None),  # 9: stop
    (6.574, 1.06, (1.773, 49.62)),  # 10
    (-4.553, 0.4, (1.923, 20.88)),
    (5.492, 0.36, None),
    (12.391, 1.17, (1.74, 49.1)),
    (-6.442, 1.89, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.700544e-03, -1.023635e-04, 1.898112e-06, -1.211579e-08),
    4: (-1.0, 3.80709e-03, 1.987742e-04, -1.463066e-05, 1.758136e-07),
    5: (0.0, -2.691462e-03, 1.159825e-04, 1.251088e-06, 0.0),
    6: (0.0, 9.469219e-04, 1.127789e-04, 3.405438e-07, 0.0),
    7: (0.0, 7.819787e-04, 7.981969e-05, -5.219877e-06, 0.0),
    8: (0.0, 3.694638e-04, 2.788199e-05, -2.070721e-06, 0.0),
    13: (0.0, -1.881749e-03, 9.691677e-04, -2.83368e-05, 0.0),
    14: (0.0, 1.230888e-03, 3.798748e-04, 7.461032e-05, 0.0),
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
