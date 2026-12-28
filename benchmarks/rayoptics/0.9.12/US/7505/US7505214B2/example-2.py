"""US7505214B2/example-2: camera lens, 12 elements, 7.05 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 7.05 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.313, 1.4, (1.84666, 23.9)),  # 1
    (21.579, 1.2, (1.69591, 17.7)),
    (26.702, 5.4, (1.48749, 70.2)),
    (-145.649, 0.2, None),
    (22.431, 3.9, (1.603112, 60.6)),  # 5
    (142.419, 0.79, None),
    (67.799, 0.8, (1.882997, 40.8)),
    (7.461, 3.04, None),
    (-18.478, 0.65, (1.48749, 70.2)),
    (23.37, 0.8, None),  # 10
    (15.221, 1.5, (1.92286, 18.9)),
    (43.076, 22.1, None),
    (11.065, 3.0, (1.6935, 53.2)),
    (258.471, 1.46, None),
    (0.0, 2.4, None),  # 15: stop
    (28.629, 0.65, (1.84666, 23.9)),
    (9.217, 0.49, None),
    (19.22, 2.1, (1.583126, 59.4)),
    (-107.249, 5.96, None),
    (15.414, 2.8, (1.834807, 42.7)),  # 20
    (-15.151, 0.6, (1.84666, 23.9)),
    (-1548.56, 6.0, None),
    (0.0, 1.1, (1.5, 60)),
    (0.0, 0.8, (1.55, 70)),
    (0.0, 0.73, None),  # 25
    (0.0, 0.56, (1.5, 60)),
    (0.0, 2.870639, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.563151, -1.42807e-05, -8.61976e-08, -9.72875e-10),
    18: (4.82109, -9.90828e-05, 1.01528e-07, -3.9891e-09),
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
