"""US8248715B2/example-9: camera lens, 6 elements, 1.45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.45 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.1926, 1.0938, (1.755, 52.3)),  # 1
    (4.3916, 2.475, None),
    (0.0, 0.8, (1.755, 52.3)),
    (3.4899, 1.6635, None),
    (-28.5642, 2.4, (1.9229, 20.9)),  # 5
    (-7.0607, 2.9498, None),  # 6: stop
    (0.0, 1.9004, None),
    (11.7305, 2.8, (1.755, 52.3)),
    (-3.4584, 0.3502, None),
    (-2.9601, 1.0003, (1.9229, 18.9)),  # 10
    (-6.4556, 0.1, None),
    (5.5165, 2.2004, (1.713, 53.9)),
    (-177.1909, 2.3303, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.5, None),  # 15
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
