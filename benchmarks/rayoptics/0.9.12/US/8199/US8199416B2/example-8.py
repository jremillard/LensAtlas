"""US8199416B2/example-8: camera lens, 4 elements, 2.642 mm, f/2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.642 / 2.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.3529, 2.4175, (1.5362, 56)),  # 1
    (-3.0059, 1.2222, None),
    (0.0, 0.175, None),  # 3: stop
    (-152.2296, 1.2597, (1.59143, 61.2)),
    (-1.2822, 0.4067, None),  # 5
    (-0.6707, 0.35, (1.63813, 23.2)),
    (-1.147, 0.5266, None),
    (1.6644, 0.7541, (1.5362, 56)),
    (2.1532, 0.7592, None),
    (0.0, 0.5, (1.51825, 64.1)),  # 10
    (0.0, 0.4, None),
]

CONICS = {
    1: 0.26286288,
    2: -6.1881161,
    4: -76177227000000.0,
    5: -2.2060153,
    6: -1.1826928,
    7: -0.2643017,
    8: 0.43097689,
    9: -3.2329182,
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
