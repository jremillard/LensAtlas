"""US9632288B2/example-1: camera lens, 6 elements, 4.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.3645, 1.50001, (1.7725, 49.6)),  # 1
    (2.8412, 1.7, None),
    (19.8425, 2.73472, (1.883, 40.8)),
    (-8.5729, 0.25002, None),
    (0.0, 1.2978, None),  # 5: stop
    (24.9302, 0.8, (1.9229, 18.9)),
    (7.1108, 0.5, None),
    (0.0, 2.6, (1.7725, 49.6)),
    (-5.7288, 0.10724, None),
    (7.6421, 3.0, (1.618, 63.3)),  # 10
    (-7.6422, 1.00004, None),
    (-7.0265, 0.80002, (1.9229, 18.9)),
    (-49.9721, 0.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 2.49157, None),  # 15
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
