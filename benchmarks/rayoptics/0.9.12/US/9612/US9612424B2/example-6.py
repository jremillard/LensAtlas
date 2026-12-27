"""US9612424B2/example-6: camera lens, 16 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.811503, 0.1926, (1.7859, 44.2)),  # 1
    (-44.122145, 0.008, None),
    (2.521631, 0.0982, (1.497, 81.54)),
    (0.887334, 0.4852, None),
    (2.482931, 0.0622, (1.6968, 55.53)),  # 5
    (1.116216, 0.359, None),
    (-1.017341, 0.0529, (1.80809, 22.76)),
    (3.498217, 0.1706, (1.43875, 94.93)),
    (-5.641608, 0.0885, None),
    (-8.819018, 0.2327, (1.834, 37.16)),  # 10
    (-1.418622, 0.0076, None),
    (3.395143, 0.2018, (1.84139, 24.56)),
    (-4.731431, 0.6353, None),
    (1.37101, 0.2881, (1.6968, 55.53)),
    (-1.943081, 0.0481, (1.53172, 48.84)),  # 15
    (0.997555, 0.2113, None),
    (0.0, 0.268, None),  # 17: stop
    (6.45911, 0.0561, (1.83481, 42.73)),
    (0.952846, 0.2645, (1.497, 81.54)),
    (-1.261655, 0.0622, None),  # 20
    (-0.760596, 0.0481, (1.56732, 42.82)),
    (-9.799699, 0.008, None),
    (4.651409, 0.3972, (1.43875, 94.93)),
    (-0.691673, 0.0513, (1.84666, 23.78)),
    (-0.867648, 0.008, None),  # 25
    (7.996745, 0.1742, (1.71299, 53.87)),
    (-3.649802, 0.008, None),
    (11.552676, 0.1218, (1.834, 37.16)),
    (-11.552676, 0.2005, None),
    (0.0, 0.0922, (1.51633, 64.14)),  # 30
    (0.0, 1.12, None),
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
