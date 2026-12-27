"""US7633688B2/example-5: camera lens, 7 elements, 1.25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.3214, 1.0, (1.7859, 44.2)),  # 1
    (4.2461, 2.405, None),
    (6.4906, 1.0, (1.62041, 60.29)),
    (2.7866, 2.2, None),
    (-14.0681, 1.0, (1.62041, 60.29)),  # 5
    (3.6367, 1.0, None),
    (10.2603, 2.3, (1.80518, 25.42)),
    (-4.8061, 1.78, None),
    (0.0, 0.615, None),
    (-31.8452, 1.0, (1.78472, 25.68)),  # 10
    (2.4643, 3.5, (1.60311, 60.64)),
    (-4.0091, 0.2, None),
    (8.6154, 2.0, (1.52542, 55.78)),
    (-8.8168, 1.379, None),
    (0.0, 2.081, (1.51633, 64.14)),  # 15
    (0.0, 0.52, None),
    (0.0, 0.52, (1.51633, 64.14)),
    (0.0, 0.5, None),  # 18: stop
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (8.615, 0.0, -5.40588e-03, 1.51109e-03, -2.91534e-04),
    14: (-8.817, 0.0, -3.0806e-03, 9.16385e-05, 3.96691e-05),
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
