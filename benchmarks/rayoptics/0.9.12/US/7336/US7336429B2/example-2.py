"""US7336429B2/example-2: camera lens, 16 elements, 55 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 55 / 4.12

ROWS = [  # radius (0 is flat), thickness, index
    (85.7087, 2.0, 1.84666),  # 1
    (57.5735, 5.5745, 1.49782),
    (-222.0109, 10.3, None),
    (63.6511, 3.839, 1.48749),
    (1451.7746, 2.4186, None),  # 5
    (-118.8637, 1.2, 1.772499),
    (33.5785, 3.2606, None),
    (-27.6308, 1.2, 1.772499),
    (27.4073, 3.5535, 1.84666),
    (-169.046, 18.99366, None),  # 10
    (0.0, 1.4, None),  # 11: stop
    (120.6398, 3.2381, 1.595509),
    (-49.3276, 0.2, None),
    (66.106, 4.5917, 1.49782),
    (-28.9658, 1.2, 1.84666),  # 15
    (-67.2049, 0.2, None),
    (21.0635, 3.0894, 1.595509),
    (39.6345, 7.5924, None),
    (850.6075, 1.1, 1.84666),
    (34.7015, 3.3055, 1.48749),  # 20
    (-54.7399, 3.0, None),
    (139.2837, 2.643, 1.805181),
    (-32.2926, 1.1, 1.8044),
    (30.489, 7.6355, None),
    (32.0587, 3.2001, 1.595509),  # 25
    (-107.8477, 2.2346, None),
    (-18.0875, 1.1, 1.7725),
    (-35.7802, 40.829641, None),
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
