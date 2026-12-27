"""US9986157B2/embodiment-2: camera lens, 6 elements, 6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.98, 1.55, (1.6204, 60.3)),  # 1
    (4.91, 2.44, None),
    (-12.59, 2.21, (1.7519, 31)),
    (-8.87, 4.28, None),
    (5.21, 1.97, (1.6204, 60.3)),  # 5
    (-12.14, 0.73, None),
    (0.0, 0.56, None),  # 7: stop
    (-5.12, 1.47, (1.7552, 27.6)),
    (7.04, 0.26, None),
    (-35.76, 1.45, (1.7138, 47.4)),  # 10
    (-5.95, 0.1, None),
    (13.86, 1.55, (1.6353, 57.5)),
    (-12.17, 2.37, None),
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
