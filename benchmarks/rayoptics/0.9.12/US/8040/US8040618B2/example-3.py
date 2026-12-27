"""US8040618B2/example-3: camera lens, 6 elements, 4.75 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.75 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.24, 2.1, (1.90366, 31.3)),  # 1
    (2.841, 1.95, None),
    (18.38, 2.15, (1.84666, 23.8)),
    (-6.547, 0.78, None),
    (0.0, 1.02, None),  # 5: stop
    (-9.186, 0.7, (1.92286, 18.9)),
    (15.73, 0.75, None),
    (0.0, 2.2, (1.713, 53.9)),
    (-5.53, 0.2, None),
    (9.193, 2.52, (1.788, 47.4)),  # 10
    (-9.193, 1.09, None),
    (-5.876, 0.65, (1.92286, 18.9)),
    (-17.48, 4.93, None),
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
