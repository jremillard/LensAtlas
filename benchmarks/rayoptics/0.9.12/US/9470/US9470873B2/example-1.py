"""US9470873B2/example-1: camera lens, 15 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.11242, 0.1817, (1.83481, 42.73)),  # 1
    (-110.65537, 0.0069, None),
    (1.55675, 0.0759, (1.497, 81.54)),
    (0.68679, 0.3437, None),
    (-2.18192, 0.0517, (1.84661, 23.78)),  # 5
    (1.18063, 0.3789, None),
    (-2.54861, 0.2079, (1.90366, 31.32)),
    (-1.48287, 0.0334, None),
    (1.34965, 0.1655, (1.90366, 31.32)),
    (0.0, 0.2248, None),  # 10
    (-12.28776, 0.0517, (1.57501, 41.5)),
    (1.87326, 0.1293, None),
    (-1.30818, 0.0521, (1.84661, 23.78)),
    (-3.45566, 0.1034, (1.497, 81.54)),
    (-1.82957, 0.0069, None),  # 15
    (-6.02933, 0.1189, (1.84661, 23.78)),
    (-1.60481, 0.0793, None),
    (0.0, 0.2299, None),  # 18: stop
    (3.35631, 0.0886, (1.804, 46.57)),
    (-7.2965, 0.2045, None),  # 20
    (9.60747, 0.0414, (1.62588, 35.7)),
    (1.10598, 0.05, None),
    (2.60843, 0.3175, (1.497, 81.54)),
    (-0.61801, 0.2045, (1.84661, 23.78)),
    (-1.42137, 0.0069, None),  # 25
    (-13.1729, 0.0803, (1.57099, 50.8)),
    (-3.29527, 0.351, None),
    (0.0, 0.1672, (1.58913, 61.14)),
    (-1.46758, 0.8775, None),
    (0.0, 0.0793, (1.51633, 64.14)),  # 30
    (0.0, 0.2757, None),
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
