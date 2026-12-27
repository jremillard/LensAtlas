"""US8953260B2/embodiment-4: camera lens, 7 elements, 43.8 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 43.8 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (106.929, 1.0, (1.806099, 33.3)),  # 1
    (21.582, 5.78, (1.72916, 54.7)),
    (-104.298, 0.1, None),
    (22.213, 3.03, (1.8042, 46.5)),
    (36.887, 3.86, None),  # 5
    (-81.867, 1.0, (1.534463, 65.2)),
    (19.742, 7.03, None),
    (0.0, 9.49, None),  # 8: stop
    (350.0, 3.13, (1.7725, 49.6)),
    (-36.069, 4.45, None),  # 10
    (28.13, 4.47, (1.83481, 42.7)),
    (-52.565, 1.22, None),
    (-42.536, 1.0, (1.784719, 25.7)),
    (25.5, 21.34, None),
    (0.0, 2.0, (1.516798, 64.2)),  # 15
    (0.0, 0.1, None),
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
