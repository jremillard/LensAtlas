"""US10101575B2/example-6: wide-angle lens, 6 elements, 0.44 mm, f/2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.44 / 2.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.25, (1.883, 40.76)),  # 1
    (0.442, 0.42, None),
    (-5.14, 0.7, (1.69895, 30.13)),
    (-0.9, 0.05, None),
    (0.0, 0.31, (1.514, 85.67)),  # 5
    (0.0, 0.05, None),
    (0.0, 0.05, None),  # 7: stop
    (0.0, 0.25, (1.883, 40.76)),
    (1.578, 0.67, (1.51633, 64.14)),
    (-1.264, 0.03, None),  # 10
    (0.0, 0.03, None),
    (0.0, 0.03, None),
    (1.572, 0.78, (1.72916, 54.68)),
    (-0.925, 0.25, (1.95906, 17.47)),
    (-2.261, 0.36, None),  # 15
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.52, (1.5051, 63.26)),
    (0.0, -0.013186, None),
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
