"""US8054562B2/example-12: camera lens, 6 elements, 5.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.7 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.11, 2.0, (1.7725, 49.6)),  # 1
    (3.03, 1.15, None),
    (10.98, 2.5, (1.883, 40.8)),
    (-17.03, 0.95, None),
    (-13.49, 1.2, (1.8467, 23.8)),  # 5
    (11.16, 0.45, None),
    (0.0, 0.04, None),  # 7: stop
    (0.0, 2.9, (1.755, 52.3)),
    (-5.37, 0.15, None),
    (8.87, 3.5, (1.755, 52.3)),  # 10
    (-8.87, 1.0, None),
    (-7.0, 0.8, (1.9229, 18.9)),
    (-73.6, 3.35, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.6, None),  # 15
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
# From surface 13, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[12:-1])
)
print(json.dumps(out))
