"""US9817217B2/example-4: camera lens, 6 elements, 5.54 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.54 / 1.59

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-31.099, 0.8, (1.51633, 64.14)),  # 1
    (6.709, 0.89, None),
    (10.603, 1.61, (1.92286, 18.9)),
    (200.0, 2.58, None),
    (0.0, 0.91, None),  # 5: stop
    (-4.207, 1.28, (1.84666, 23.78)),
    (9.953, 2.24, (1.741, 52.64)),
    (-6.141, 0.15, None),
    (27.966, 1.92, (1.7725, 49.6)),
    (-12.485, 0.15, None),  # 10
    (8.631, 2.0, (1.804, 46.58)),
    (18.321, 1.0, None),
    (0.0, 0.3, (1.54437, 70.71)),
    (0.0, 4.8, None),
    (0.0, 0.4, (1.5068, 46.07)),  # 15
    (0.0, 0.996803, None),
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
