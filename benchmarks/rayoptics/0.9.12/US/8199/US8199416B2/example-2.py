"""US8199416B2/example-2: camera lens, 4 elements, 2.37 mm, f/2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.37 / 2.71

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.237, 2.738, (1.8881, 40.8)),  # 1
    (-3.846, 1.785, None),
    (0.0, 0.152, None),  # 3: stop
    (4.63, 1.644, (1.5182, 64.1)),
    (-1.283, 0.322, None),  # 5
    (-0.543, 0.35, (1.6197, 25.5)),
    (-1.08, 0.204, None),
    (1.705, 1.001, (1.5362, 56)),
    (6.681, 0.466, None),
    (0.0, 0.98, (1.5182, 64.1)),  # 10
    (0.0, 0.4, None),
]

CONICS = {
    1: -0.6209282,
    2: -1.1991034,
    4: 3.873214,
    5: -2.865558,
    6: -2.020369,
    7: -5.137743,
    8: -0.5203249,
    9: 5.405598,
}  # by surface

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
    if number in CONICS:
        sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=CONICS[number])
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
