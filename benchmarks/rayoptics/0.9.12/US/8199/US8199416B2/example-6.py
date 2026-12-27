"""US8199416B2/example-6: camera lens, 4 elements, 2.641 mm, f/2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.641 / 2.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.439, 0.84, (1.8881, 40.8)),  # 1
    (-2.526, 1.087, None),
    (0.0, 0.035, None),  # 3: stop
    (4.431, 1.713, (1.5661, 60.7)),
    (-1.34, 0.32, None),  # 5
    (-0.52, 0.388, (1.855, 23.8)),
    (-1.022, 0.091, None),
    (1.629, 1.068, (1.6998, 55.5)),
    (5.027, 0.471, None),
    (0.0, 0.98, (1.5182, 64.1)),  # 10
    (0.0, 0.4, None),
]

CONICS = {
    1: -1.0900547,
    2: -2.216693,
    4: -3.119,
    5: -2.782157,
    6: -1.9651467,
    7: -3.682487,
    8: -0.545459,
    9: 1.896911,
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
