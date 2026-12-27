"""US8873160B2/example-6: telephoto lens, 13 elements, 59.75 mm, f/3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 59.75 / 3.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-384.561, 4.5, (1.6696, 32.12)),  # 1
    (-41.352, 0.1, None),
    (50.72, 3.59, (1.64418, 58.12)),
    (-231.483, 1.3, None),
    (-42.09, 1.6, (1.84666, 23.78)),  # 5
    (-1306.032, 0.1, None),
    (24.583, 4.06, (1.48801, 70.2)),
    (-75.294, 0.14, None),
    (-60.714, 1.2, (1.73719, 53.62)),
    (15.727, 3.02, None),  # 10
    (-40.972, 1.2, (1.64522, 33.44)),
    (15.858, 3.07, (1.85923, 28.25)),
    (-58.365, 6.24, None),
    (0.0, 6.06, None),  # 14: stop
    (86.122, 2.96, (1.48824, 70.17)),  # 15
    (-43.966, 0.1, None),
    (196.25, 4.0, (1.68207, 56.44)),
    (-16.094, 1.2, (1.84666, 23.78)),
    (-34.37, 4.05, None),
    (42.804, 1.2, (1.55281, 63.79)),  # 20
    (14.435, 23.74, None),
    (-25.188, 1.2, (1.50883, 67.82)),
    (57.077, 4.5, (1.76703, 48.11)),
    (-26.093, 21.45, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
