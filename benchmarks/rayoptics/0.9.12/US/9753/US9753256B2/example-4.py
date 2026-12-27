"""US9753256B2/example-4: camera lens, 6 elements, 10.06 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 10.06 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.0226, 1.7, (1.5891, 61.1)),  # 1
    (6.0755, 1.50011, None),
    (-159.897, 2.25009, (1.618, 63.3)),
    (-12.8941, 0.10004, None),
    (5.4931, 2.50002, (1.883, 40.8)),  # 5
    (10.8698, 0.70207, None),
    (0.0, 0.2, None),  # 7: stop
    (-899.2125, 0.84998, (1.9229, 18.9)),
    (5.3897, 0.79998, None),
    (-11.9284, 2.9, (1.883, 40.8)),  # 10
    (-7.3561, 0.1, None),
    (8.1255, 2.3, (1.618, 63.3)),
    (-80.0, 5.0, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.45507, None),  # 15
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
