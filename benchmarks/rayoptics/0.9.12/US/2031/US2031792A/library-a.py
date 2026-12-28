"""US2031792A/library-a: symmetric wide-angle lens of the Topogon type. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

CROWN, FLINT = (1.6201, 60.4), (1.7172, 29.5)
ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.25, 4.44, CROWN),
    (16.55, 0.02, None),
    (9.094, 0.5, FLINT),
    (7.35, 6.49, None),
    (0.0, 6.49, None),  # stop
    (-7.35, 0.5, FLINT),
    (-9.094, 0.02, None),
    (-16.55, 4.44, CROWN),
    (-11.25, 51.94152138, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["image", "f/#"], value=12.5)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=45.0, flds=[0.0, 30.0, 45.0])
osp["wvls"] = WvlSpec([(486.1327, 1.0), (587.5618, 1.0), (656.2725, 1.0)], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 5:
        sm.set_stop()
opm.update_model()

print(json.dumps({"f": float(opm["analysis_results"]["parax_data"].fod.efl)}))
