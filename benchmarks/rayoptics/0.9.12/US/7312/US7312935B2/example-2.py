"""US7312935B2/example-2: camera lens, 8 elements, 51.8 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 51.8 / 1.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.969, 4.76, (1.7951, 48.3)),  # 1
    (-2707.826, 1.37, None),
    (31.136, 3.6, (1.885, 41)),
    (53.389, 1.76, None),
    (171.615, 4.3, (1.6636, 30.8)),  # 5
    (18.045, 1.0, (1.5912, 31.7)),
    (20.535, 7.32, None),
    (0.0, 8.09, None),  # 8: stop
    (-18.791, 2.56, (1.861, 26.8)),
    (-355.861, 4.97, (1.7368, 52)),  # 10
    (-28.736, 0.15, None),
    (-146.911, 4.43, (1.8815, 41.2)),
    (-32.915, 0.15, None),
    (100.019, 3.19, (1.78, 50)),
    (-296.6298, 37.50668, None),  # 15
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
