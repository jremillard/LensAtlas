"""US11009676B2/example-5: telephoto lens, 11 elements, 48.515 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 48.515 / 2.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (196.68312, 8.0, (1.84666, 23.78)),  # 1
    (231.7474, 10.114, None),
    (36.79526, 3.406, (1.6516, 58.55)),
    (96.97495, 0.1, None),
    (21.26741, 6.059, (1.618, 63.33)),  # 5
    (-74.5929, 0.81, (1.53172, 48.84)),
    (14.04541, 6.28, None),
    (0.0, 7.135, None),  # 8: stop
    (-16.73696, 0.87, (1.56732, 42.82)),
    (26.82531, 10.0, (1.618, 63.33)),  # 10
    (-26.02106, 0.2, None),
    (-548.42711, 3.021, (1.6516, 58.55)),
    (-55.25956, 0.2, None),
    (491.0826, 10.0, (1.6516, 58.55)),
    (-119.7611, 3.219, None),  # 15
    (-131.93625, 5.395, (1.59551, 39.24)),
    (27.2336, 7.0, (1.83481, 42.72)),
    (-56.44266, 5.227, None),
    (-34.56818, 1.0, (1.69895, 30.13)),
    (2777777.7778, 5.0, None),  # 20
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.328, None),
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
