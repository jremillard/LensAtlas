"""US10241306B2/example-1: telephoto lens, 19 elements, 391.988 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 391.988 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (156.832, 12.0, (1.48749, 70.23)),  # 1
    (975.891, 14.0, None),
    (76.441, 14.0, (1.43875, 94.66)),
    (225.601, 30.254, None),
    (137.293, 3.2, (1.804, 46.58)),  # 5
    (46.986, 14.5, (1.43875, 94.66)),
    (584.139, 0.819, None),
    (73.885, 11.5, (1.43875, 94.66)),
    (-193.29, 2.8, (1.6968, 55.53)),
    (131.732, 30.161, None),  # 10
    (170.2, 6.342, (1.69895, 30.13)),
    (-126.703, 1.772, (1.91082, 35.25)),
    (-2889.433, 3.0, None),
    (0.0, 19.0, None),  # 14: stop
    (359.25, 2.1, (1.8081, 22.76)),  # 15
    (-120.79, 0.85, (1.7432, 49.34)),
    (33.468, 28.4, None),
    (32.651, 1.0, (1.92286, 20.88)),
    (25.167, 5.0, (1.48749, 70.23)),
    (-105.351, 3.6, None),  # 20
    (100.678, 3.0, (1.8081, 22.76)),
    (-47.455, 0.9, (1.734, 51.47)),
    (20.878, 4.279, None),
    (-33.846, 0.9, (1.713, 53.87)),
    (107.524, 3.267, None),  # 25
    (45.267, 6.7, (1.60342, 38.03)),
    (-32.937, 2.2, (1.92286, 20.88)),
    (-56.485, 0.2, None),
    (62.735, 7.5, (1.738, 32.26)),
    (-28.328, 2.3, (1.92286, 20.88)),  # 30
    (-84.12, 32.981381, None),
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
