"""US11994745B2/embodiment-1: camera lens, 9 elements, 35 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 35 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.641, 2.82, (1.8081, 22.76)),  # 1
    (42.407, 0.2, None),
    (17.806, 6.27, (1.497, 81.54)),
    (1633.777, 0.243, None),
    (119.959, 2.0, (1.6134, 44.27)),  # 5
    (11.434, 4.66, None),
    (0.0, 4.78, None),  # 7: stop
    (-13.365, 1.5, (1.8548, 24.8)),
    (58.53, 6.0, (1.497, 81.54)),
    (-17.008, 1.329, None),  # 10
    (61.353, 5.2, (1.9053, 35.04)),
    (-36.177, 1.797, None),
    (19.74, 8.35, (1.497, 81.54)),
    (-16.759, 2.0, (1.5174, 52.2)),
    (14.063, 3.396, None),  # 15
    (47.525, 5.88, (1.762, 40.1)),
    (-195.809, 15.164, None),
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
