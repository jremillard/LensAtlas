"""US11252394B2/embodiment-1: wide-angle lens, 11 elements, 5.57 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 5.57 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.782, 1.75, (2.001, 29.1)),  # 1
    (10.263, 7.49, None),
    (14.582, 0.95, (2.001, 29.1)),
    (8.736, 4.58, None),
    (-40.268, 1.0, (1.772, 50)),  # 5
    (18.947, 2.55, None),
    (19.251, 3.23, (1.68134, 31.9)),
    (-25.358, 0.5, None),
    (44.5, 0.8, (1.43875, 94.7)),
    (13.913, 4.0, None),  # 10
    (0.0, 13.5, (1.51633, 64.1)),
    (0.0, 1.5, None),
    (0.0, 0.5, None),  # 13: stop
    (19.58, 3.29, (1.5231, 50.8)),
    (-11.282, 1.0, (1.95375, 32.3)),  # 15
    (-16.753, 1.01, None),
    (0.0, 13.4, (1.51633, 64.1)),
    (0.0, 1.56, None),
    (37.785, 1.46, (1.58313, 59.4)),
    (101.565, 0.1, None),  # 20
    (11.866, 4.98, (1.43875, 94.7)),
    (-18.915, 0.75, (2.0033, 28.3)),
    (19.599, 0.5, None),
    (19.286, 4.78, (1.43875, 94.7)),
    (-16.809, 13.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -4.90105e-05, -1.57449e-08, -1.85511e-09),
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
