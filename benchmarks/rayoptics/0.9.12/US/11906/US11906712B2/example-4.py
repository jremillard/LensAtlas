"""US11906712B2/example-4: wide-angle lens, 6 elements, 0.422 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 7
EPD = 0.422 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.915, 0.45, (1.883, 40.7)),  # 1
    (1.001, 0.857, None),
    (0.0, 2.732, (1.883, 40.7)),
    (0.0, 0.1, None),
    (-2.411, 1.021, (1.9229, 18.9)),  # 5
    (-2.04, 0.05, None),
    (0.0, 0.05, None),  # 7: stop
    (1.643, 1.379, (1.4387, 94.9)),
    (-1.169, 0.4, (1.9229, 18.9)),
    (-2.291, 0.05, None),  # 10
    (1.559, 1.02, (1.883, 40.7)),
    (-1.159, 0.4, (1.9229, 18.9)),
    (0.0, 0.2, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.03, None),  # 15
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
