"""US7295381B2/example-1: camera lens, 7 elements, 5.66 mm, f/3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.66 / 3.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-28.404, 0.7, (1.638539, 55.4)),  # 1
    (7.053, 0.65, None),
    (7.505, 1.8, (1.84666, 23.9)),
    (11.801, 20.87, None),
    (0.0, 0.44, None),  # 5: stop
    (27.092, 1.4, (1.834, 37.2)),
    (-62.667, 0.1, None),
    (6.296, 2.15, (1.701536, 41.2)),
    (-13.179, 2.0, (1.805181, 25.4)),
    (4.967, 2.96, None),  # 10
    (12.8, 1.2, (1.834807, 42.7)),
    (-2062.312, 3.95, None),
    (16.42, 1.5, (1.51633, 64.1)),
    (-54.239, 3.96, None),
    (0.0, 1.3, (1.51633, 64.1)),  # 15
    (0.0, 0.503833, None),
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
