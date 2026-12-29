"""US9257470B2/example-3: camera lens, 3 elements, 4.565 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # the stop is 0 in front of it, no result depends on that
EPD = 4.565 / 2.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.5502, 1.04433, (1.52528, 55.98)),  # 1: stop
    (7.2278, 0.53487, None),
    (-1.77007, 0.39136, (1.61422, 25.58)),
    (-3.83009, 0.37033, None),
    (2.89854, 1.30455, (1.52528, 65.95)),  # 5
    (3.70629, 0.5254, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.3, None),
    (0.0, 0.15, (1.45844, 67.83)),
    (0.0, 0.31088, None),  # 10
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
