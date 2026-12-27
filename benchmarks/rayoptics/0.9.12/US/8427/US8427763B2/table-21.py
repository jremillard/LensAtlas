"""US8427763B2/table-21: camera lens, 9 elements, 32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.9228, 4.35, (1.5924, 68.36)),  # 1
    (268.2548, 0.1, None),
    (24.4064, 3.53, (1.5924, 68.36)),
    (60.0552, 0.1, None),
    (19.8422, 3.97, (1.816, 46.62)),  # 5
    (20.9876, 1.77, None),
    (68.628, 1.3, (1.6727, 32.1)),
    (10.9636, 4.16, None),
    (0.0, 4.76, None),  # 9: stop
    (-11.7583, 1.3, (1.6727, 32.1)),  # 10
    (70.5542, 4.53, (1.883, 40.76)),
    (-19.8231, 0.1, None),
    (861.2368, 2.91, (1.755, 52.32)),
    (-33.5214, 1.2, None),
    (40.311, 4.53, (1.883, 40.76)),  # 15
    (-29.5297, 1.67, (1.76182, 26.52)),
    (129.4578, 8.1721, None),
    (0.0, 1.0, (1.5168, 64.1)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.5168, 64.1)),  # 20
    (0.0, 0.4, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.511943, None),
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
