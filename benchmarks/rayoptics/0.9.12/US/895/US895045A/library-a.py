"""US895045A/library-a: two-doublet camera lens, f = 100, f/12.5. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
STOP = 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.5, 2.9, (1.6489, 25.45)),
    (5.8, 1.3, (1.6031, 28.99)),
    (18.6, 1.5, ()),
    (0.0, 1.5, ()),
    (-12.8, 1.1, (1.5154, 42.55)),
    (18.6, 1.8, (1.6112, 41.32)),
    (-14.3, 98.28319721, ()),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=8.0)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=30.0, flds=[0.0, 20.0, 30.0])
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *glass])
    if number == STOP:
        sm.set_stop()
opm.update_model()

print(json.dumps({"f": opm["analysis_results"]["parax_data"].fod.efl}))
