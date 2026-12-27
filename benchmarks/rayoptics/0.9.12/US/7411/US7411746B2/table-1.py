"""US7411746B2/table-1: camera lens, 9 elements, 21.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.486, 3.62, (1.6968, 55.5)),  # 1: stop
    (113.238, 0.1, None),
    (20.902, 1.1, (1.804, 46.6)),
    (8.178, 6.75, None),
    (36.561, 1.24, (1.7725, 49.6)),  # 5
    (8.178, 5.67, (1.69895, 30.1)),
    (6403.341, 4.0, None),
    (-20.013, 2.59, (1.72916, 54.7)),
    (-8.6, 1.0, (1.74077, 27.8)),
    (0.0, 2.37, (1.62299, 58.2)),  # 10
    (-19.142, 0.1, None),
    (-65.119, 0.1, (1.52972, 42.7)),
    (-69.548, 2.68, (1.7725, 49.6)),
    (-14.886, 36.701028, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.1055e-05, -1.2824e-08),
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
