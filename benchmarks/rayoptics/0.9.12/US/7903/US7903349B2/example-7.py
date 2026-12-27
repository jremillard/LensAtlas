"""US7903349B2/example-7: camera lens, 5 elements, 4.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.5 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.48, 2.0, (1.5503, 46.3)),  # 1
    (4.797, 2.22, None),
    (48.0, 2.2, (1.83849, 42.3)),
    (-7.324, 2.0, None),
    (3.869, 1.5, (1.82851, 43.4)),  # 5
    (11.21, 0.43, None),
    (0.0, 0.29, None),  # 7: stop
    (20.15, 0.87, (1.92286, 18.9)),
    (2.547, 0.8, None),
    (7.659, 2.35, (1.81951, 44.4)),  # 10
    (-4.894, 3.28, None),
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
