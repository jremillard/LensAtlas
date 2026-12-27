"""US12591124B2/example-3: camera lens, 6 elements, 200 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 160.0, None),  # 1: stop
    (119.6, 14.0, (1.4978, 82.57)),
    (-87.8, 7.0, (1.6074, 56.74)),
    (83.68, 9.5, None),
    (92.19, 14.0, (1.4978, 82.57)),  # 5
    (-665.19, 44.0, None),
    (227.2, 12.0, (1.6477, 33.73)),
    (-235.4, 0.5, None),
    (57.79, 19.0, (1.4978, 82.57)),
    (1369.4, 18.0, (1.673, 38.15)),  # 10
    (36.76, 101.44, None),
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
