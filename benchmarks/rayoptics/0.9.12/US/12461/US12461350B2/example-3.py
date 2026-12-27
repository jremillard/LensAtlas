"""US12461350B2/example-3: telephoto lens, 7 elements, 134.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 134.5 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.6385, 14.0, (1.65722, 53.95)),  # 1
    (-472.514, 3.0, (1.60342, 38.03)),
    (581.3292, 6.697, None),
    (47.6794, 8.0, (1.71999, 50.27)),
    (100.3777, 2.893, None),  # 5
    (455.0701, 3.0, (1.75692, 31.59)),
    (33.8823, 10.0, None),
    (0.0, 31.515, None),  # 8: stop
    (-37.4864, 3.0, (1.68893, 31.16)),
    (-888.7196, 6.578, None),  # 10
    (-315.8841, 5.481, (1.76684, 46.78)),
    (-48.1649, 1.0, None),
    (127.262, 3.935, (1.795, 45.31)),
    (-323.149, 63.501005, None),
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
