"""US11252394B2/embodiment-4: wide-angle lens, 9 elements, 1.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.8 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.246, 1.75, (1.95375, 32.3)),  # 1
    (8.333, 9.26, None),
    (-934.503, 0.95, (1.95375, 32.3)),
    (11.819, 5.54, None),
    (-18.679, 1.0, (1.88067, 41.1)),  # 5
    (13.556, 0.65, None),
    (18.4, 1.85, (1.89286, 20.4)),
    (-28.681, 17.0, None),
    (0.0, 8.0, None),
    (0.0, 2.18, None),  # 10: stop
    (20.0, 1.92, (1.51633, 64.1)),
    (-74.59, 6.0, None),
    (0.0, 6.0, None),
    (36.227, 1.57, (1.43875, 94.9)),
    (-32.397, 1.43, None),  # 15
    (541.636, 2.57, (1.43875, 94.9)),
    (-8.431, 0.5, None),
    (-12.76, 1.2, (1.95375, 32.3)),
    (79.88, 0.5, None),
    (11.804, 2.53, (1.43875, 94.9)),  # 20
    (-19.379, 13.12, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 6.44677e-05, -5.47254e-06, 2.43046e-07, -6.92399e-09, 7.73097e-11),
    14: (0.0, -3.11886e-04, -3.26508e-06, -1.1252e-07, 0.0, 0.0),
    21: (0.0, 1.15426e-07, 1.95918e-08, 6.6305e-10, 0.0, 0.0),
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
