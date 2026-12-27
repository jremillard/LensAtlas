"""US7289275B2/example-10: camera lens, 7 elements, 4.69 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.69 / 2.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.388, 1.8, (1.882997, 40.8)),  # 1
    (5.087, 2.9, None),
    (9.529, 1.75, (1.92286, 18.9)),
    (16.168, 20.79, None),
    (0.0, 0.1, None),  # 5: stop
    (13.199, 1.5, (1.693501, 53.2)),
    (554.461, 0.1, None),
    (6.184, 2.25, (1.696797, 55.5)),
    (-18.358, 1.6, (1.901355, 31.6)),
    (5.115, 0.81, None),  # 10
    (22.733, 1.3, (1.719995, 50.2)),
    (-16.955, 5.06, None),
    (16.884, 1.6, (1.48749, 70.2)),
    (-49.68, 3.58, None),
    (0.0, 1.0, (1.51633, 64.1)),  # 15
    (0.0, 0.500551, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.49618, 8.75196e-04, -3.59972e-07, 3.46972e-10),
    8: (-0.433552, 1.86343e-04, 5.39556e-06, 0.0),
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
