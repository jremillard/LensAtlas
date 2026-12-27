"""US9405095B2/example-3: camera lens, 9 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.63712, 14.331, (1.70154, 41.24)),  # 1
    (2014.52281, 0.133, None),
    (53.9351, 11.385, (1.71299, 53.87)),
    (68.84798, 2.906, None),
    (54.93004, 9.353, (1.8061, 33.27)),  # 5
    (64.00342, 1.854, None),
    (124.15715, 3.332, (1.84666, 23.78)),
    (29.33479, 23.493, None),
    (0.0, 12.556, None),  # 9: stop
    (-27.90285, 2.013, (1.58144, 40.75)),  # 10
    (-2720.71456, 11.605, (1.71299, 53.87)),
    (-37.01591, 0.132, None),
    (255.17819, 4.433, (1.744, 44.78)),
    (-109.0286, 14.799, None),
    (162.9107, 11.555, (1.497, 81.54)),  # 15
    (-90.89983, 2.667, (1.84666, 23.78)),
    (-186.79591, 37.332, None),
    (0.0, 1.333, (1.5168, 64.2)),
    (0.0, 0.267, None),
    (0.0, 1.733, (1.5168, 64.2)),  # 20
    (0.0, 7.759, None),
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
