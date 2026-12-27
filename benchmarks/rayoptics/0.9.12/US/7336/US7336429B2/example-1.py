"""US7336429B2/example-1: camera lens, 15 elements, 56.1 mm, f/4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 56.1 / 4.09

ROWS = [  # radius (0 is flat), thickness, index
    (417.4993, 2.0, 1.84666),  # 1
    (133.3491, 4.4536, 1.49782),
    (-141.7114, 14.30036, None),
    (64.452, 4.0807, 1.48749),
    (2262.3455, 2.13584, None),  # 5
    (-462.4291, 1.2, 1.772499),
    (17.9498, 3.2808, 1.84666),
    (45.2562, 2.8986, None),
    (-34.5394, 1.2, 1.772499),
    (-1213.4241, 23.67293, None),  # 10
    (0.0, 1.4, None),  # 11: stop
    (99.1963, 3.9731, 1.743997),
    (-48.2869, 0.2, None),
    (38.2868, 4.3528, 1.49782),
    (-35.8183, 1.2, 1.805181),  # 15
    (240.5647, 0.2, None),
    (20.8737, 3.2567, 1.48749),
    (31.2716, 6.8444, None),
    (-65.0908, 1.8463, 1.48749),
    (-40.2149, 3.0001, None),  # 20
    (196.1377, 2.4039, 1.805181),
    (-31.659, 1.1, 1.804398),
    (36.1156, 10.1524, None),
    (47.4244, 2.7602, 1.70154),
    (-74.0896, 1.5079, None),  # 25
    (-20.8104, 1.1, 1.72342),
    (-58.1366, 39.479428, None),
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
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
