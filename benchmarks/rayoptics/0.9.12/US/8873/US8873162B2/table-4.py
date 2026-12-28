"""US8873162B2/table-4: telephoto lens, 13 elements, 167.3 mm, f/4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 167.3 / 4.4

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (193.452, 8.8, 1.48915),  # 1: stop
    (-461.963, 0.3, None),
    (133.33, 13.8, 1.49845),
    (-203.627, 1.3, None),
    (-199.963, 4.3, 1.61669),  # 5
    (199.963, 89.054, None),
    (172.546, 8.4, 1.62409),
    (-60.561, 2.4, 1.61669),
    (76.744, 35.773, None),
    (8008.43, 2.3, 1.48915),  # 10
    (97.756, 5.0, None),
    (-107.668, 2.0, 1.73234),
    (68.366, 5.0, 1.81264),
    (346.508, 101.408, None),
    (116.707, 5.0, 1.59143),  # 15
    (-150.657, 6.0, None),
    (-45.364, 3.5, 1.76167),
    (-59.427, 0.5, None),
    (65.995, 5.0, 1.62033),
    (-202.293, 0.5, None),  # 20
    (54.889, 5.5, 1.62033),
    (-223.543, 2.0, 1.61669),
    (31.631, 9.961, None),
    (0.0, 107.254, 1.57125),
    (0.0, 31.994, None),  # 25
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
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
