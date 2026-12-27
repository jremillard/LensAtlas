"""US8427763B2/table-4: camera lens, 9 elements, 32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.0, 3.53, (1.5924, 68.36)),  # 1
    (234.8452, 0.1, None),
    (24.4487, 3.93, (1.5924, 68.36)),
    (79.8238, 0.1, None),
    (19.5757, 5.63, (1.816, 46.62)),  # 5
    (19.2626, 1.57, None),
    (48.1037, 0.8, (1.6727, 32.1)),
    (10.9088, 4.05, None),
    (0.0, 4.23, None),  # 9: stop
    (-12.2741, 0.8, (1.6989, 30.13)),  # 10
    (59.2157, 5.08, (1.883, 40.76)),
    (-19.1818, 0.1, None),
    (-122.251, 2.09, (1.755, 52.32)),
    (-42.578, 0.1, None),
    (38.5205, 4.67, (1.883, 40.76)),  # 15
    (-25.0706, 4.03, (1.7618, 26.52)),
    (-223.277, 7.59, None),
    (0.0, 1.0, (1.5168, 64.1)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.5168, 64.1)),  # 20
    (0.0, 0.4, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.5, None),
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
