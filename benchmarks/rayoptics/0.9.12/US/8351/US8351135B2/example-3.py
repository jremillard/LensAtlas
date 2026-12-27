"""US8351135B2/example-3: camera lens, 4 elements, 2.551 mm, f/2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.551 / 2.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.076, 1.297, (1.8081, 46.6)),  # 1
    (-3.108, 1.279, None),
    (0.0, 0.6, None),  # 3: stop
    (3.529, 1.595, (1.5362, 56)),
    (-0.706, 0.105, None),  # 5
    (-0.524, 0.56, (1.855, 23.8)),
    (-1.07, 0.081, None),
    (1.357, 0.702, (1.5362, 56)),
    (1.098, 0.896, None),
    (0.0, 0.3, (1.5182, 64.1)),  # 10
    (0.0, 0.4, None),
]

CONICS = {
    1: -0.5976389,
    2: -2.150732,
    4: 6.333006,
    5: -5.157875,
    6: -3.552472,
    7: -4.905066,
    8: -5.216663,
    9: -2.696644,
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
