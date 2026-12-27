"""US7312935B2/example-8: camera lens, 6 elements, 100 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.721, 7.59, (1.885, 41)),  # 1
    (162.194, 0.15, None),
    (37.531, 6.8, (1.811, 46.7)),
    (74.835, 3.0, (1.6356, 22.7)),
    (212.059, 8.01, (1.85, 23)),  # 5
    (23.371, 10.71, None),
    (0.0, 15.69, None),  # 7: stop
    (-29.589, 7.53, (1.85, 23)),
    (-40.187, 0.15, None),
    (357.666, 7.71, (1.6947, 54.4)),  # 10
    (-60.971, 46.310712, None),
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
