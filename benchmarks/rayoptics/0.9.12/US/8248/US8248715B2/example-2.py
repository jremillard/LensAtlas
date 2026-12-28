"""US8248715B2/example-2: camera lens, 6 elements, 2.16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.84, 1.0, (1.755, 52.3)),  # 1
    (4.42, 1.81, None),
    (10.45, 0.8, (1.755, 52.3)),
    (3.22, 2.18, None),
    (9.56, 2.4, (1.9229, 20.9)),  # 5
    (-54.1, 2.31, None),
    (0.0, 0.59, None),  # 7: stop
    (9.46, 2.8, (1.755, 52.3)),
    (-3.6, 0.3, None),
    (-3.04, 0.8, (1.9229, 18.9)),  # 10
    (-7.52, 0.1, None),
    (6.88, 2.2, (1.713, 53.9)),
    (-28.81, 2.84, None),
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
