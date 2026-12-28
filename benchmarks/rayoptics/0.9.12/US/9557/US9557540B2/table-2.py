"""US9557540B2/table-2: telephoto lens, 19 elements, 294.894 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 294.894 / 4.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (105.798, 5.5, (1.48749, 70.23)),  # 1
    (192.463, 31.336, None),
    (67.537, 11.6, (1.497, 81.54)),
    (-650.917, 2.0, (1.734, 51.47)),
    (292.344, 27.708, None),  # 5
    (86.044, 2.0, (1.834, 37.16)),
    (41.513, 9.8, (1.48749, 70.23)),
    (-234.925, 1.115, None),
    (49.5, 7.9, (1.43875, 94.93)),
    (-120.588, 2.0, (1.755, 52.32)),  # 10
    (85.25, 3.176, None),
    (-159.12, 2.0, (1.8044, 39.59)),
    (185.28, 3.5, (1.8081, 22.76)),
    (-182.761, 2.755, None),
    (0.0, 21.854, None),  # 15: stop
    (1235.721, 1.8, (1.84666, 23.78)),
    (-129.241, 0.1, None),
    (-129.241, 1.0, (1.713, 53.87)),
    (32.003, 22.511, None),
    (35.348, 1.0, (1.92286, 18.9)),  # 20
    (23.584, 5.3, (1.53996, 59.46)),
    (-95.147, 3.1, None),
    (210.359, 3.3, (1.84666, 23.78)),
    (-34.267, 0.9, (1.7725, 49.6)),
    (26.998, 3.917, None),  # 25
    (-40.458, 0.8, (1.72916, 54.68)),
    (52.932, 3.3, None),
    (64.666, 3.85, (1.72047, 34.71)),
    (-94.366, 1.022, None),
    (53.29, 8.1, (1.56732, 42.82)),  # 30
    (-28.431, 1.5, (1.92286, 18.9)),
    (-43.962, 33.359218, None),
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
