"""US12461350B2/example-4: telephoto lens, 7 elements, 134.5 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 134.5 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.63, 14.0, (1.6524, 55.27)),  # 1
    (-478.9193, 3.0, (1.60342, 38.03)),
    (617.6279, 6.825, None),
    (48.2184, 8.0, (1.71999, 50.27)),
    (100.0115, 3.34, None),  # 5
    (527.3219, 3.0, (1.75692, 31.59)),
    (34.1526, 10.0, None),
    (0.0, 31.171, None),  # 8: stop
    (-36.985, 3.0, (1.68893, 31.16)),
    (-446.7241, 6.454, None),  # 10
    (-224.0071, 5.3, (1.76684, 46.78)),
    (-47.0811, 1.0, None),
    (122.1049, 4.011, (1.795, 45.31)),
    (-311.1802, 63.499235, None),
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
