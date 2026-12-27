"""US7787196B2/example-11: camera lens, 6 elements, 11.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 11.9 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.68, 2.9, (1.755, 52.3)),  # 1
    (-27.45, 0.3, None),
    (0.0, 0.5, None),  # 3: stop
    (-7.23, 2.15, (1.62, 36.3)),
    (5.45, 3.4, (1.8348, 42.7)),  # 5
    (-8.55, 0.14, None),
    (22.45, 1.89, (1.8348, 42.7)),
    (71.46, 0.98, None),
    (-4.56, 0.91, (1.9229, 18.9)),
    (-11.46, 1.67, (1.883, 40.8)),  # 10
    (-10.98, 2.27, None),
    (0.0, 0.9, (1.5231, 54.5)),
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
