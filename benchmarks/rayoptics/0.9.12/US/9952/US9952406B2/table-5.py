"""US9952406B2/table-5: camera lens, 7 elements, 4.386 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.386 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.186, 0.368, (1.544, 56.1)),  # 1: stop
    (4.26, 0.1, None),
    (2.946, 0.423, (1.544, 56.1)),
    (-5.824, 0.1, None),
    (-6.306, 0.24, (1.639, 23.2)),  # 5
    (4.638, 0.3, None),
    (13.116, 0.318, (1.639, 23.2)),
    (-83.608, 0.102, None),
    (-4.616, 0.3, (1.544, 56.1)),
    (-4.751, 0.112, None),  # 10
    (-3.645, 0.537, (1.544, 56.1)),
    (-1.619, 0.691, None),
    (-5.209, 0.493, (1.534, 55.7)),
    (2.039, 0.166, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.614, None),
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
