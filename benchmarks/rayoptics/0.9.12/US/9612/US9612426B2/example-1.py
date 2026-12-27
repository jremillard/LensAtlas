"""US9612426B2/example-1: telephoto lens, 11 elements, 1 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 1.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.494234, 0.0462, (1.5168, 64.2)),  # 1
    (0.0, 0.0041, None),
    (0.364845, 0.118, (1.497, 81.54)),
    (2.282456, 0.0182, None),
    (0.351479, 0.0457, (1.5168, 64.2)),  # 5
    (0.478681, 0.0364, None),
    (2.081053, 0.0209, (1.6134, 44.27)),
    (0.223391, 0.0158, None),
    (0.263812, 0.0696, (1.618, 63.33)),
    (1.160473, 0.0201, (1.6134, 44.27)),  # 10
    (0.23915, 0.069, None),
    (0.0, 0.1302, None),  # 12: stop
    (-0.259672, 0.0152, (1.84661, 23.78)),
    (-1.510917, 0.0506, (1.92286, 20.88)),
    (-0.397829, 0.0034, None),  # 15
    (1.328409, 0.0546, (1.48749, 70.23)),
    (-0.394975, 0.0804, None),
    (1.072838, 0.0352, (1.83481, 42.73)),
    (-1.487902, 0.0204, None),
    (-1.137359, 0.0201, (1.6398, 34.46)),  # 20
    (1.137358, 0.2672, None),
    (0.0, 0.0101, (1.5168, 64.2)),
    (0.0, 0.002, None),
    (0.0, 0.0131, (1.5168, 64.2)),
    (0.0, 0.0586, None),  # 25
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
