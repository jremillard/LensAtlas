"""US8040618B2/example-4: camera lens, 6 elements, 4.54 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.54 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.661, 2.2, (1.883, 40.8)),  # 1
    (2.841, 1.78, None),
    (34.09, 1.6, (1.92286, 18.9)),
    (-6.352, 0.1, None),
    (0.0, 0.98, None),  # 5: stop
    (-6.298, 0.7, (1.92286, 18.9)),
    (12.83, 0.75, None),
    (-59.8, 2.59, (1.713, 53.9)),
    (-4.704, 1.19, None),
    (8.701, 2.42, (1.755, 52.3)),  # 10
    (-7.66, 1.1, None),
    (-4.999, 0.65, (1.92286, 18.9)),
    (-10.0, 4.59, None),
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
