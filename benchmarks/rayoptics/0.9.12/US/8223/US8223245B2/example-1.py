"""US8223245B2/example-1: camera lens, 6 elements, 16.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.818, 2.5, (1.92286, 18.9)),  # 1
    (12.441, 1.78, None),
    (18.159, 3.39, (1.883, 40.8)),
    (-116.869, 0.2, None),
    (8.064, 3.25, (1.883, 40.8)),  # 5
    (15.874, 0.96, None),
    (16.881, 0.85, (1.92286, 18.9)),
    (6.717, 1.08, None),  # 8: stop
    (0.0, 0.37, None),
    (25.436, 0.81, (1.6398, 34.5)),  # 10
    (5.437, 2.0, None),
    (9.752, 2.62, (1.788, 47.4)),
    (-17.458, 5.760999, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
