"""US10663705B2/example-7: camera lens, 12 elements, 16.66 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.66 / 1.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (16.125, 6.97, None),
    (29.591, 4.37, (1.84666, 23.78)),
    (103.166, 1.2, (1.437, 95)),
    (19.711, 15.57, None),  # 5
    (-16.595, 4.1, (1.59551, 39.24)),
    (37.147, 6.02, (1.618, 63.33)),
    (-57.498, 1.1, None),
    (0.0, 1.4, None),  # 9: stop
    (41.78, 4.79, (1.80139, 45.46)),  # 10
    (-54.286, 0.2, None),
    (164.256, 1.5, (1.85478, 24.8)),
    (83.954, 4.44, (1.497, 81.61)),
    (-35.424, 0.73, None),
    (71.58, 1.2, (1.85478, 24.8)),  # 15
    (23.525, 6.27, None),
    (28.159, 5.5, (1.79952, 42.22)),
    (1984.563, 2.6, None),
    (43.251, 1.2, (1.84666, 23.78)),
    (26.498, 5.57, None),  # 20
    (81.401, 3.13, (1.85135, 40.1)),
    (-97.149, 15.78, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.11598e-08, 1.3622e-09, 0.0, 0.0),
    2: (-0.61, 4.85768e-06, 1.05229e-08, 0.0, 0.0),
    10: (0.0, -3.02186e-06, 9.47984e-09, -1.70103e-12, 0.0),
    11: (0.0, 1.40851e-05, 4.65529e-09, 7.42704e-12, 0.0),
    22: (0.0, 6.29976e-06, -4.34187e-09, 9.6135e-11, -6.34737e-14),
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
