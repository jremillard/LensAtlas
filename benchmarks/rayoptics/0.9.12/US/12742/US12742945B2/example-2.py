"""US12742945B2/example-2: wide-angle lens, 11 elements, 5.74 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 5.74 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.477, 1.94, (1.95375, 32.3)),  # 1
    (13.39, 10.1, None),
    (36.545, 1.05, (1.83481, 42.7)),
    (20.546, 3.0, None),
    (61.673, 1.05, (1.854, 40.4)),  # 5
    (9.845, 2.09, None),
    (11.893, 3.5, (1.85478, 24.8)),
    (14.071, 6.9, None),
    (0.0, 13.25, (1.51633, 64.1)),
    (0.0, 1.0, None),  # 10
    (18.144, 0.75, (1.91082, 35.3)),
    (10.52, 4.25, (1.5927, 35.3)),
    (-33.345, 1.0, None),
    (0.0, 1.0, None),  # 14: stop
    (0.0, 13.0, (1.51633, 64.1)),  # 15
    (0.0, 1.72, None),
    (44.257, 0.94, (1.95375, 32.3)),
    (18.233, 3.15, (1.497, 81.5)),
    (-35.627, 0.0, None),
    (14.043, 6.91, (1.43875, 94.7)),  # 20
    (-17.502, 0.3, None),
    (-37.189, 4.08, (1.497, 81.5)),
    (-10.631, 0.83, (2.001, 29.1)),
    (-54.546, 4.27, None),
    (0.0, 11.46, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 9.42786e-06, -1.81797e-07, 2.6038e-09, -9.7991e-12),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
