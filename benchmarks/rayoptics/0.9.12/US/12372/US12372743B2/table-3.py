"""US12372743B2/table-3: camera lens, 13 elements, 16 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 16 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.6, 5.526, (1.804, 46.53)),  # 1
    (-3183.846, 0.38, None),
    (122.865, 1.4, (1.5163, 64.14)),
    (13.764, 6.317, None),
    (-47.14, 1.2, (1.9229, 18.9)),  # 5
    (19.673, 7.605, None),
    (-87.937, 1.2, (1.5163, 64.14)),
    (29.255, 6.357, (1.7995, 42.22)),
    (-29.338, 2.863, None),
    (25.625, 5.4, (1.8929, 20.36)),  # 10
    (83.743, 9.155, None),
    (0.0, 2.625, None),  # 12: stop
    (-42.892, 1.0, (1.738, 32.33)),
    (15.814, 4.872, (1.497, 81.54)),
    (-25.453, 0.4, None),  # 15
    (200.0, 4.287, (1.497, 81.54)),
    (-12.493, 1.0, (1.8929, 20.36)),
    (-26.273, 0.2, None),
    (41.159, 5.048, (1.5952, 67.73)),
    (-12.948, 1.0, (1.5174, 52.2)),  # 20
    (19.477, 1.326, None),
    (27.026, 2.922, (1.9037, 31.34)),
    (-142.591, 17.773, None),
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
print(json.dumps(out))
