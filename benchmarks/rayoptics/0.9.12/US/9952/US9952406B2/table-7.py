"""US9952406B2/table-7: camera lens, 7 elements, 4.294 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.294 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.957, 0.369, (1.544, 56.1)),  # 1: stop
    (3.273, 0.1, None),
    (2.922, 0.395, (1.544, 56.1)),
    (-9.89, 0.1, None),
    (-11.571, 0.24, (1.639, 23.2)),  # 5
    (4.736, 0.204, None),
    (3.225, 0.301, (1.544, 56.1)),
    (4.458, 0.292, None),
    (-6.636, 0.388, (1.544, 56.1)),
    (-2.827, 0.091, None),  # 10
    (-2.549, 0.402, (1.639, 23.2)),
    (-2.415, 0.255, None),
    (7.668, 0.824, (1.534, 55.7)),
    (1.542, 0.238, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.609, None),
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
