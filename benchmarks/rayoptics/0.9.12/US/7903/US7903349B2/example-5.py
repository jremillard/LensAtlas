"""US7903349B2/example-5: camera lens, 5 elements, 6.44 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.44 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-17.87, 0.9, (1.58144, 40.7)),  # 1
    (4.411, 2.22, None),
    (19.01, 1.67, (1.83481, 42.7)),
    (-14.9, 0.2, None),
    (5.633, 2.14, (1.83481, 42.7)),  # 5
    (-46.52, 0.39, None),
    (0.0, 0.89, None),  # 7: stop
    (86.95, 0.8, (1.92286, 18.9)),
    (3.171, 0.8, None),
    (6.346, 2.46, (1.83481, 42.7)),  # 10
    (-10.47, 4.99, None),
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
