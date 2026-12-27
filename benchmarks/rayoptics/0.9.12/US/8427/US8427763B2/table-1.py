"""US8427763B2/table-1: camera lens, 9 elements, 32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.9228, 4.3, (1.5924, 68.36)),  # 1
    (228.3618, 0.1, None),
    (26.0101, 3.39, (1.5924, 68.36)),
    (63.1641, 0.1, None),
    (19.3125, 4.33, (1.816, 46.62)),  # 5
    (20.7366, 1.7, None),
    (60.3267, 1.3, (1.6727, 32.1)),
    (10.9478, 4.14, None),
    (0.0, 4.55, None),  # 9: stop
    (-12.1627, 1.0, (1.6727, 32.1)),  # 10
    (69.4239, 5.19, (1.883, 40.76)),
    (-20.9084, 0.1, None),
    (270.4986, 2.85, (1.755, 52.32)),
    (-37.4965, 0.1, None),
    (46.6626, 4.5, (1.883, 40.76)),  # 15
    (-25.936, 2.99, (1.7618, 26.52)),
    (258.698, 7.98, None),
    (0.0, 1.0, (1.5168, 64.1)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.5168, 64.1)),  # 20
    (0.0, 0.4, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.5, None),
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
