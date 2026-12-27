"""US7952813B2/table-9: camera lens, 6 elements, 6.45 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.45 / 3.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.708, 0.86, (1.883, 40.8)),  # 1: stop
    (5.594, 1.26, None),
    (9.805, 1.79, (1.60641, 27.2)),
    (-431.893, 12.77, None),
    (4.959, 1.67, (1.883, 40.8)),  # 5
    (-9.114, 0.65, (1.80518, 25.4)),
    (14.146, 0.7, None),
    (11.369, 0.5, (1.60641, 27.2)),
    (4.649, 4.51, None),
    (16.718, 1.93, (1.54358, 55.7)),  # 10
    (-41.284, 2.78, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.51, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.576908, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.4409e-04, -1.8974e-06, -2.5861e-07, 2.2287e-08),
    4: (0.0, -2.6934e-04, -1.1659e-05, -6.7269e-08, 1.7042e-09),
    8: (0.0, 6.0799e-05, -1.8751e-04, -4.1067e-05, 4.8219e-06),
    9: (0.0, 4.201e-03, -1.0048e-04, 2.1174e-05, 2.5633e-07),
    10: (0.0, 4.5177e-04, -5.3144e-05, 4.9966e-06, -1.0826e-07),
    11: (0.0, 9.7248e-04, -1.4316e-04, 1.0781e-05, -2.294e-07),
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
