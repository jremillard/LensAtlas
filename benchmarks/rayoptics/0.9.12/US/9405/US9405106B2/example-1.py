"""US9405106B2/example-1: camera lens, 14 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.78494, 0.21135, (1.72916, 54.68)),  # 1
    (9.115908, 0.00238, None),
    (1.13297, 0.23805, (1.8061, 33.27)),
    (0.604269, 0.15954, None),
    (1.681453, 0.0476, (1.48749, 70.23)),  # 5
    (0.496523, 0.11903, None),
    (0.647244, 0.21424, (1.76182, 26.52)),
    (1.004037, 0.04835, None),
    (5.365038, 0.0476, (1.48749, 70.23)),
    (0.581188, 0.13951, None),  # 10
    (-0.552693, 0.14307, (1.497, 81.54)),
    (-0.371302, 0.14283, (1.834, 37.16)),
    (-0.595704, 0.00238, None),
    (1.118642, 0.33351, (1.497, 81.54)),
    (-0.532675, 0.08451, (1.51823, 58.9)),  # 15
    (-1.046698, 0.13657, None),
    (0.0, 0.41156, None),  # 17: stop
    (-12.37235, 0.15933, (1.497, 81.54)),
    (-0.560183, 0.0357, (1.79952, 42.22)),
    (-1.118128, 0.32351, None),  # 20
    (1.388605, 0.10107, (1.497, 81.54)),
    (11.860127, 0.06097, None),
    (2.218952, 0.04761, (1.804, 46.58)),
    (0.898894, 0.26511, None),
    (1.058433, 0.194, (1.72916, 54.68)),  # 25
    (-12.91019, 0.23805, None),
    (0.0, 0.05475, (1.51633, 64.14)),
    (0.0, 0.40157, None),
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
