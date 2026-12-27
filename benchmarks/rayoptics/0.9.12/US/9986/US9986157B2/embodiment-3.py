"""US9986157B2/embodiment-3: camera lens, 6 elements, 6.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 6.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.78, 1.6, (1.5395, 65.5)),  # 1
    (5.07, 3.54, None),
    (-13.7, 2.3, (1.6944, 30.5)),
    (-8.7, 5.02, None),
    (4.56, 2.0, (1.5002, 66.1)),  # 5
    (-9.58, 0.25, None),
    (0.0, 1.0, None),  # 7: stop
    (-4.48, 1.5, (1.7552, 27.6)),
    (7.2, 0.7, None),
    (-91.89, 1.5, (1.7318, 45.8)),  # 10
    (-5.06, 0.2, None),
    (7.72, 1.5, (1.6408, 56.6)),
    (25.0, 2.22, None),
    (0.0, 1.5, (1.5168, 64.2)),
    (0.0, 3.0, None),  # 15
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.15, None),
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
