"""US8351135B2/example-2: camera lens, 4 elements, 2.553 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.553 / 2.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.116, 2.497, (1.5362, 56)),  # 1
    (-3.276, 1.476, None),
    (0.0, 0.149, None),  # 3: stop
    (5.549, 2.3, (1.5362, 56)),
    (-0.705, 0.089, None),  # 5
    (-0.467, 0.351, (1.6381, 23.2)),
    (-0.748, 0.094, None),
    (2.944, 0.7, (1.5362, 56)),
    (1.198, 1.027, None),
    (0.0, 0.3, (1.5182, 64.1)),  # 10
    (0.0, 0.4, None),
]

CONICS = {
    1: -0.6081996,
    2: -1.2289463,
    4: 32.64977,
    5: -4.382133,
    6: -3.138252,
    7: -4.230202,
    8: -11.00011,
    9: -1.07256099,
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
