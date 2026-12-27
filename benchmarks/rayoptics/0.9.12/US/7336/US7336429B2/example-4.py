"""US7336429B2/example-4: camera lens, 15 elements, 55 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 55 / 4.12

ROWS = [  # radius (0 is flat), thickness, index
    (308.4134, 2.0, 1.84666),  # 1
    (106.2789, 4.6315, 1.49782),
    (-126.8152, 10.30017, None),
    (53.1668, 4.2221, 1.48749),
    (1871.9288, 2.12646, None),  # 5
    (-546.3334, 1.2, 1.772499),
    (16.4234, 3.4716, 1.84666),
    (39.8409, 3.1014, None),
    (-32.6699, 1.2, 1.772499),
    (2314.4234, 23.79408, None),  # 10
    (0.0, 1.4, None),  # 11: stop
    (84.7022, 3.2501, 1.743997),
    (-48.5064, 0.2, None),
    (36.9013, 4.5791, 1.49782),
    (-34.5264, 1.2, 1.805181),  # 15
    (241.1237, 0.2, None),
    (21.7937, 2.3239, 1.48749),
    (31.364, 7.4049, None),
    (-70.1682, 1.8928, 1.48749),
    (-39.7784, 3.0027, None),  # 20
    (225.188, 2.3992, 1.805181),
    (-31.0187, 1.1, 1.804398),
    (36.9108, 10.1647, None),
    (49.6909, 3.1938, 1.70154),
    (-79.7645, 1.5415, None),  # 25
    (-20.948, 1.1, 1.72342),
    (-52.3428, 38.999405, None),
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
