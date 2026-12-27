"""US9195029B2/table-30: camera lens, 6 elements, 5.183 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.183 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.03, None),  # 1: stop
    (2.8129, 0.582, (1.547, 56.1)),
    (-100.0, 0.112, None),
    (9.0359, 0.526, (1.547, 56.1)),
    (-3.8048, 0.1, None),  # 5
    (-4.5721, 0.736, (1.62, 25.6)),
    (6.8279, 0.518, None),
    (-1.9263, 0.777, (1.547, 56.1)),
    (-1.5686, 0.119, None),
    (-1.9306, 0.52, (1.547, 56.1)),  # 10
    (-2.7908, 0.395, None),
    (2.1374, 0.8, (1.547, 56.1)),
    (1.4874, 0.556, None),
    (0.0, 0.3, (1.519, 64.2)),
    (0.0, 0.548, None),  # 15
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
