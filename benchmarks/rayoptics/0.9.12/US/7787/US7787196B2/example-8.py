"""US7787196B2/example-8: camera lens, 6 elements, 15.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 15.7 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.2, 3.16, (1.834, 37.2)),  # 1
    (19.38, 0.3, None),
    (0.0, 0.5, None),  # 3: stop
    (-13.91, 0.61, (1.6727, 32.1)),
    (6.09, 3.87, (1.713, 53.9)),  # 5
    (-13.01, 0.23, None),
    (20.77, 3.0, (1.8348, 42.7)),
    (341.18, 1.62, None),
    (-5.07, 1.81, (1.8467, 23.8)),
    (-9.62, 1.76, (1.5168, 64.2)),  # 10
    (-9.26, 2.38, None),
    (0.0, 0.9, (1.5168, 64.2)),
    (0.0, 1.0, None),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
