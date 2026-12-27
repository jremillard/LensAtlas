"""US9632288B2/example-2: camera lens, 6 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.9924, 1.6, (1.9037, 31.3)),  # 1
    (3.5934, 1.49997, None),
    (28.6783, 2.2, (1.9037, 31.3)),
    (-8.5038, 2.8672, None),
    (0.0, 0.3, None),  # 5: stop
    (24.0488, 0.85, (1.9229, 18.9)),
    (7.4118, 0.4, None),
    (0.0, 2.25, (1.883, 40.8)),
    (-6.4263, 0.10724, None),
    (6.5803, 3.07272, (1.618, 63.3)),  # 10
    (-6.5869, 0.80286, None),
    (-5.7646, 0.65, (1.9229, 18.9)),
    (-111.3766, 0.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 2.20577, None),  # 15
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
