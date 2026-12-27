"""US9753256B2/example-8: camera lens, 6 elements, 10.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 10.1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.0, 1.29999, (1.5891, 61.1)),  # 1
    (6.7473, 1.69999, None),
    (32.8984, 2.29999, (1.618, 63.3)),
    (-14.2287, 0.19999, None),
    (5.554, 2.5, (1.883, 40.8)),  # 5
    (8.4699, 0.5, None),
    (0.0, 0.34338, None),  # 7: stop
    (-112.8004, 0.8, (1.9229, 18.9)),
    (5.8224, 0.8, None),
    (-10.0632, 2.5, (1.883, 40.8)),  # 10
    (-6.475, 0.2, None),
    (8.6908, 2.3, (1.618, 63.3)),
    (-80.0, 5.95709, None),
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
