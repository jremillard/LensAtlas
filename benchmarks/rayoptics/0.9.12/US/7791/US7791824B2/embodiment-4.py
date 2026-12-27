"""US7791824B2/embodiment-4: camera lens, 9 elements, 84.02 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 84.02 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.461, 9.106, (1.618, 63.4)),  # 1
    (-353.881, 0.1, None),
    (40.112, 9.848, (1.8042, 46.5)),
    (147.822, 0.778, None),
    (224.791, 2.5, (1.71736, 29.5)),  # 5
    (29.131, 2.047, None),
    (35.404, 6.484, (1.497, 81.6)),
    (81.451, 6.041, None),
    (-148.61, 3.683, (1.84666, 23.8)),
    (-52.435, 1.8, (1.6485, 53)),  # 10
    (32.325, 14.849, None),
    (0.0, 4.307, None),  # 12: stop
    (-47.483, 2.382, (1.72825, 28.3)),
    (61.565, 7.266, (1.816, 46.6)),
    (-44.23, 0.1, None),  # 15
    (56.697, 4.088, (1.8042, 46.5)),
    (1000.0, 37.01, None),
    (0.0, 2.5, (1.5168, 64.2)),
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
