"""US7643228B2/embodiment-14: camera lens, 12 elements, 24.48 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 24.48 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.826, 3.49, (1.62, 60.3)),  # 1
    (356.14, 0.15, None),
    (52.319, 1.0, (1.8823, 38.8)),
    (19.042, 6.35, None),
    (23.018, 2.93, (1.8549, 24.6)),  # 5
    (39.827, 3.93, None),
    (23.589, 0.9, (1.885, 41)),
    (11.029, 4.03, None),
    (67.716, 3.48, (1.8653, 28.6)),
    (-104.585, 1.9, None),  # 10
    (-89.294, 6.0, (1.5386, 48.1)),
    (100.213, 1.63, None),
    (0.0, 0.18, None),  # 13: stop
    (41.507, 5.21, (1.8125, 46.6)),
    (-21.714, 3.25, None),  # 15
    (-23.26, 3.0, (1.8539, 24.2)),
    (26.429, 0.6, (1.6356, 22.7)),
    (76.433, 0.05, (1.5648, 20)),
    (48.627, 1.27, None),
    (-38.277, 1.92, (1.6142, 60.6)),  # 20
    (-18.636, 0.15, None),
    (447.518, 2.58, (1.78, 50)),
    (-29.043, 38.004567, None),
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
