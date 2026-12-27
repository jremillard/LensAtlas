"""US11079569B2/embodiment-2: camera lens, 5 elements, 2.872 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.872 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.363, 0.641, (1.74, 55)),  # 1
    (2.419, 4.315, None),
    (0.0, -0.019, None),  # 3: stop
    (26.779, 2.423, (1.77, 49.6)),
    (-12.178, 1.452, None),  # 5
    (-15.199, 0.83, (1.95, 30.9)),
    (-6.411, 0.099, None),
    (6.984, 2.504, (1.62, 63.4)),
    (-4.431, 0.4, (2.1, 17)),
    (-11.72, 4.53, None),  # 10
    (0.0, 0.4, (1.52, 54.5)),
    (0.0, 0.125, None),
]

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
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
