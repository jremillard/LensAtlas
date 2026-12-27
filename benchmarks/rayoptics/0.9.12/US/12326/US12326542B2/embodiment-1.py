"""US12326542B2/embodiment-1: camera lens, 10 elements, 84 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 84 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.666, 8.676, (1.94595, 17.98)),  # 1
    (194.255, 5.0, None),
    (34.856, 10.554, (1.60311, 60.69)),
    (17746.93, 1.7, (1.94595, 17.98)),
    (25.829, 4.615, None),  # 5
    (32.439, 5.868, (1.8042, 46.5)),
    (141.515, 1.45428, None),
    (393.149, 1.7, (1.72825, 28.32)),
    (26.869, 9.25601, None),
    (0.0, 1.455, None),  # 10: stop
    (85.562, 5.0, (1.84666, 23.78)),
    (19.536, 6.016, (1.83481, 42.72)),
    (146.613, 8.02, None),
    (115.367, 5.0, (1.5168, 64.2)),
    (54.896, 7.16, (1.92286, 20.88)),  # 15
    (-48.639, 5.07, None),
    (-44.573, 1.7, (1.7725, 49.62)),
    (651.176, 15.709, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 0.5, None),  # 20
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
