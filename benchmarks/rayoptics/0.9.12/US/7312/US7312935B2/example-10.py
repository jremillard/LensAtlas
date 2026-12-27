"""US7312935B2/example-10: camera lens, 7 elements, 50 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 50 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.911, 3.47, (1.8727, 32.3)),  # 1
    (61.5, 0.3, None),
    (16.091, 4.32, (1.487, 70.4)),
    (111.986, 1.81, (1.6511, 31.8)),
    (10.821, 4.38, None),  # 5
    (0.0, 3.92, None),  # 6: stop
    (-86.245, 4.5, (1.885, 41)),
    (-24.5, 1.0, None),
    (-13.585, 1.8, (1.8478, 23.9)),
    (-46.465, 0.8, (1.6356, 22.7)),  # 10
    (-29.218, 4.77, (1.885, 41)),
    (-16.104, 37.511574, None),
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
