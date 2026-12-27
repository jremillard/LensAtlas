"""US10101575B2/example-8: wide-angle lens, 5 elements, 0.48 mm, f/2.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.48 / 2.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3, (1.883, 40.76)),  # 1
    (0.427, 0.52, None),
    (2.314, 0.3, (1.883, 40.76)),
    (0.65, 0.6, (1.62004, 36.26)),
    (-0.738, 0.02, None),  # 5
    (0.0, 0.01, None),  # 6: stop
    (0.0, 0.55, None),
    (1.578, 0.6, (1.72916, 54.68)),
    (-0.8, 0.2, (1.95906, 17.47)),
    (-2.029, 0.38, None),  # 10
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.0, (1.513, 64.01)),
    (0.0, 0.5, (1.5051, 63.26)),
    (0.0, -0.011515, None),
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
