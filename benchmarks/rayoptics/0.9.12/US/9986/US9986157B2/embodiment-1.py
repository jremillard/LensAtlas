"""US9986157B2/embodiment-1: camera lens, 6 elements, 6.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 6.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.53, 2.45, (1.7148, 47.3)),  # 1
    (5.13, 2.52, None),
    (-13.72, 2.5, (1.7552, 27.6)),
    (-8.7, 4.34, None),
    (5.41, 2.04, (1.5646, 61.6)),  # 5
    (-10.63, 0.27, None),
    (0.0, 1.04, None),  # 7: stop
    (-5.04, 1.53, (1.7187, 29.2)),
    (7.67, 0.36, None),
    (-51.17, 1.37, (1.6167, 60.5)),  # 10
    (-5.64, 0.2, None),
    (18.39, 1.53, (1.6264, 59.1)),
    (-11.56, 7.28, None),
    (0.0, 0.4, (1.5163, 64.1)),
    (0.0, 0.15, None),  # 15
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
