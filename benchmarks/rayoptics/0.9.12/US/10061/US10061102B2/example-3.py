"""US10061102B2/example-3: camera lens, 11 elements, 34.983 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 34.983 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.87887, 4.708, (1.72916, 54.68)),  # 1
    (-189.08193, 4.27, None),
    (1216.27724, 0.75, (1.80518, 25.42)),
    (18.2688, 2.496, None),
    (51.00407, 1.846, (1.95906, 17.47)),  # 5
    (127.96618, 0.1, None),
    (16.32202, 5.081, (1.95906, 17.47)),
    (16.63075, 5.447, None),
    (-15.72113, 0.75, (1.95906, 17.47)),
    (285.65226, 2.393, None),  # 10
    (0.0, 2.0, None),  # 11: stop
    (-174.50241, 6.212, (1.6516, 58.55)),
    (-25.93156, 0.1, None),
    (-67.85766, 3.724, (1.95906, 17.47)),
    (-26.57797, 6.585, None),  # 15
    (30.11319, 7.556, (1.497, 81.61)),
    (-33.32285, 0.75, (1.80518, 25.42)),
    (-111.04746, 19.996, None),
    (33.34834, 3.253, (1.84666, 23.78)),
    (14.34535, 6.033, (1.497, 81.54)),  # 20
    (-314.35935, 2.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 13.72, None),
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
