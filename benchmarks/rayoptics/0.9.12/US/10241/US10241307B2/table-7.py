"""US10241307B2/table-7: telephoto lens, 19 elements, 490 mm, f/4.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 490 / 4.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (199.403, 15.77, (1.497, 81.54)),  # 1
    (46599.85, 3.07, None),
    (100.225, 17.41, (1.43875, 94.66)),
    (268.381, 16.7, None),
    (143.05, 5.05, (1.7725, 49.6)),  # 5
    (65.168, 15.77, (1.43875, 94.66)),
    (157.327, 5.12, None),
    (135.151, 14.85, (1.43875, 94.66)),
    (-218.317, 4.1, (1.6968, 55.53)),
    (439.8, 73.27, None),  # 10
    (197.209, 6.15, (1.6398, 34.46)),
    (-86.596, 2.56, (1.91082, 35.25)),
    (-636.111, 3.38, None),
    (0.0, 17.92, None),  # 14: stop
    (358.427, 2.25, (1.8081, 22.76)),  # 15
    (-89.251, 0.92, (1.7725, 49.6)),
    (37.508, 24.79, None),
    (41.374, 1.02, (1.85478, 24.8)),
    (28.58, 5.12, (1.52249, 59.84)),
    (-125.525, 3.69, None),  # 20
    (78.814, 3.18, (1.8081, 22.76)),
    (-74.237, 0.92, (1.6779, 55.34)),
    (21.407, 5.03, None),
    (-34.836, 0.92, (1.7725, 49.6)),
    (712.849, 3.38, None),  # 25
    (44.044, 6.86, (1.673, 38.15)),
    (-35.953, 2.25, (1.94595, 17.98)),
    (-68.568, 10.55, None),
    (106.705, 6.66, (1.72825, 28.46)),
    (-28.312, 2.36, (1.92286, 20.88)),  # 30
    (-97.698, 36.97, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.11617e-08, -3.3173e-12, -4.83617e-17),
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
