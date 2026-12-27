"""US8947789B2/example-7: camera lens, 6 elements, 1.305 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.305 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4, (1.882998, 40.8)),  # 1
    (0.946, 0.3, None),
    (1.964, 1.1, (1.639799, 34.46)),
    (-1.111, 0.35, (1.804398, 39.59)),
    (0.0, 0.0, None),  # 5
    (0.4, 0.035, None),  # 6: stop
    (0.0, 0.972, (1.620408, 60.3)),
    (-1.752, 0.2, None),
    (3.565, 1.15, (1.754999, 52.32)),
    (-1.086, 0.4, (1.84666, 23.78)),  # 10
    (-3.774, 0.429, None),
    (0.0, 3.0, (1.559196, 53.9)),
    (0.0, 0.3, (1.516329, 64.1)),
    (0.0, -0.161725, None),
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
