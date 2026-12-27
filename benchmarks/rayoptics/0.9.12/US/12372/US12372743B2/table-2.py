"""US12372743B2/table-2: camera lens, 13 elements, 16.01 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 16.01 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.695, 5.679, (1.804, 46.53)),  # 1
    (-3182.289, 0.38, None),
    (122.771, 1.4, (1.5163, 64.14)),
    (13.804, 6.287, None),
    (-47.382, 1.2, (1.9229, 18.9)),  # 5
    (19.501, 7.665, None),
    (-88.131, 1.2, (1.5163, 64.14)),
    (29.255, 6.385, (1.7995, 42.22)),
    (-29.201, 2.742, None),
    (25.387, 5.4, (1.8929, 20.36)),  # 10
    (80.878, 9.028, None),
    (0.0, 2.625, None),  # 12: stop
    (-43.464, 1.0, (1.738, 32.33)),
    (15.414, 4.872, (1.497, 81.54)),
    (-25.594, 0.4, None),  # 15
    (200.0, 4.287, (1.497, 81.54)),
    (-12.5, 1.0, (1.8929, 20.36)),
    (-26.107, 0.2, None),
    (42.31, 5.048, (1.5952, 67.73)),
    (-12.839, 1.0, (1.5174, 52.2)),  # 20
    (19.708, 1.326, None),
    (27.166, 2.922, (1.9037, 31.34)),
    (-141.413, 17.79, None),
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
