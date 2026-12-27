"""US8873159B2/embodiment-2: camera lens, 10 elements, 51.84 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 51.84 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (180.683, 5.69, (1.8042, 46.5)),  # 1
    (-119.113, 0.1, None),
    (42.434, 4.35, (1.7725, 49.6)),
    (93.419, 3.96, None),
    (-80.423, 1.7, (1.7552, 27.5)),  # 5
    (24.95, 0.15, None),
    (25.468, 7.93, (1.883, 40.8)),
    (-113.724, 2.0, None),
    (511.804, 4.39, (1.84666, 23.8)),
    (-29.78, 1.2, (1.83481, 42.7)),  # 10
    (29.78, 10.536, None),
    (0.0, 3.32, None),  # 12: stop
    (-28.408, 4.0, (1.76182, 26.6)),
    (25.172, 6.75, (1.883, 40.8)),
    (-34.54, 2.96, None),  # 15
    (43.014, 5.81, (1.883, 40.8)),
    (-73.337, 1.27, None),
    (-37.293, 1.4, (1.60342, 38)),
    (0.0, 19.18, None),
    (0.0, 2.8, (1.5168, 64.2)),  # 20
    (0.0, 0.5, None),
    (0.0, -0.004632, None),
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
