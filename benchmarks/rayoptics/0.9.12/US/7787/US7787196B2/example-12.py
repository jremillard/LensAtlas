"""US7787196B2/example-12: telephoto lens, 6 elements, 18.3 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 18.3 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.68, 4.35, (1.755, 52.3)),  # 1
    (66.97, 0.25, None),
    (0.0, 1.25, None),  # 3: stop
    (-17.0, 0.61, (1.8467, 23.8)),
    (8.88, 3.4, (1.5831, 59.4)),  # 5
    (-18.77, 0.86, None),
    (18.21, 1.72, (1.755, 52.3)),
    (-120.68, 1.61, None),
    (-4.71, 1.58, (1.9229, 18.9)),
    (-4.77, 1.11, (1.713, 53.9)),  # 10
    (-9.08, 2.38, None),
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
