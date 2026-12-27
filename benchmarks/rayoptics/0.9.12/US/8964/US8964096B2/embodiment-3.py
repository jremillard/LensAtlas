"""US8964096B2/embodiment-3: camera lens, 8 elements, 50.3 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 50.3 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.064, 6.968, (1.7725, 49.6)),  # 1
    (514.332, 0.2, None),
    (32.939, 4.6, (1.910822, 35.2)),
    (45.0, 2.869, None),
    (85.312, 1.3, (1.62004, 36.3)),  # 5
    (21.512, 10.869, None),
    (0.0, 9.0, None),  # 7: stop
    (-23.473, 3.213, (1.805181, 25.4)),
    (100.0, 6.804, (1.83045, 43.2)),
    (-38.225, 0.1, None),  # 10
    (59.513, 7.297, (1.861181, 39.6)),
    (-45.0, 1.924, (1.60342, 38)),
    (40.73, 1.856, None),
    (75.725, 6.0, (1.8042, 46.5)),
    (-62.169, 37.036964, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 2.59e-06, 3.19e-10, -1.39e-12, 5.18e-15),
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
