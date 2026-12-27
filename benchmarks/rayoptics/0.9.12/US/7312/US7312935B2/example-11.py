"""US7312935B2/example-11: camera lens, 7 elements, 50 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 50 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.65, 3.11, (1.885, 41)),  # 1
    (49.625, 1.42, None),
    (16.286, 3.91, (1.5982, 61.5)),
    (66.101, 1.8, (1.6091, 35.8)),
    (10.547, 4.22, None),  # 5
    (0.0, 3.88, None),  # 6: stop
    (-64.934, 4.0, (1.885, 41)),
    (-23.648, 0.76, None),
    (-14.556, 0.88, (1.5532, 39.8)),
    (-10.69, 2.09, (1.8672, 29.5)),  # 10
    (-59.251, 5.0, (1.885, 41)),
    (-16.017, 37.484455, None),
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
