"""US7312935B2/example-1: camera lens, 8 elements, 51.8 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.8 / 1.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.846, 4.74, (1.8388, 44.3)),  # 1
    (1059.047, 1.5, None),
    (30.372, 3.56, (1.885, 41)),
    (49.954, 1.71, None),
    (132.86, 4.99, (1.6766, 29.9)),  # 5
    (19.377, 7.49, None),
    (0.0, 8.19, None),  # 7: stop
    (-17.653, 1.8, (1.8442, 23.5)),
    (-149.083, 3.91, (1.6604, 56.8)),
    (-31.705, 1.0, (1.6356, 22.7)),  # 10
    (-26.006, 0.15, None),
    (-124.728, 4.66, (1.8813, 41.2)),
    (-30.469, 0.15, None),
    (104.212, 3.29, (1.78, 50)),
    (-226.181, 37.497595, None),  # 15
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
