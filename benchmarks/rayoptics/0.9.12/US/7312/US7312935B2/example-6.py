"""US7312935B2/example-6: camera lens, 7 elements, 51.8 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 51.8 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.735, 3.95, (1.7867, 49.2)),  # 1
    (497.417, 2.0, None),
    (24.542, 3.2, (1.78, 50)),
    (40.792, 1.8, None),
    (107.73, 1.0, (1.5912, 31.7)),  # 5
    (-287.522, 2.03, (1.6625, 30.9)),
    (18.107, 6.45, None),
    (0.0, 6.12, None),  # 8: stop
    (-18.549, 2.61, (1.676, 30)),
    (-289.597, 5.0, (1.796, 48.2)),  # 10
    (-23.422, 0.15, None),
    (98.275, 2.94, (1.78, 50)),
    (-83.594, 37.514004, None),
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
