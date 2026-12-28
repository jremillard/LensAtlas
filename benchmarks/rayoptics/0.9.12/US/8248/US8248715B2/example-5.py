"""US8248715B2/example-5: camera lens, 6 elements, 2.13 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.13 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.0, 1.91, (1.8348, 42.7)),  # 1
    (4.69, 2.51, None),
    (-67.69, 0.88, (1.755, 52.3)),
    (3.63, 1.77, None),
    (9.45, 2.4, (1.8467, 23.8)),  # 5
    (-17.3, 2.97, None),
    (0.0, 1.17, None),  # 7: stop
    (13.16, 2.8, (1.755, 52.3)),
    (-3.8, 0.3, None),
    (-3.33, 0.8, (1.9229, 18.9)),  # 10
    (-8.33, 0.1, None),
    (6.78, 2.2, (1.6779, 55.3)),
    (-23.5, 3.34, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.5, None),  # 15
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
