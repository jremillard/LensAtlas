"""US9952406B2/table-3: camera lens, 7 elements, 4.574 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.574 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.95, 0.378, (1.544, 56.1)),  # 1: stop
    (3.284, 0.1, None),
    (2.921, 0.4, (1.544, 56.1)),
    (-8.375, 0.1, None),
    (-9.516, 0.22, (1.639, 23.2)),  # 5
    (4.647, 0.254, None),
    (4.611, 0.35, (1.639, 23.2)),
    (4.472, 0.141, None),
    (-38.36, 0.367, (1.544, 56.1)),
    (-3.349, 0.381, None),  # 10
    (-1.934, 0.311, (1.639, 23.2)),
    (-1.766, 0.272, None),
    (-13.212, 0.902, (1.534, 55.7)),
    (2.062, 0.176, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.605, None),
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
# From surface 14, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[13:-1])
)
print(json.dumps(out))
