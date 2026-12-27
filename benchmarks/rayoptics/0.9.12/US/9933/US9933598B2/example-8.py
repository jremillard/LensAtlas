"""US9933598B2/example-8: wide-angle lens, 6 elements, 3.42 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.42 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.551, 1.0, (1.804, 46.58)),  # 1
    (3.2415, 1.0806, None),
    (8.1024, 0.8, (1.51633, 64.14)),
    (4.1808, 0.5767, None),
    (8.8517, 1.1726, (1.834, 37.16)),  # 5
    (-51.6102, 1.8086, None),
    (0.0, 1.0, None),  # 7: stop
    (-174.1857, 2.293, (1.755, 52.32)),
    (-5.9974, 1.488, None),
    (7.4624, 2.4769, (1.62041, 60.29)),  # 10
    (-4.381, 0.0, None),
    (-4.3811, 1.0, (1.92286, 18.9)),
    (-12.9492, 5.1607, None),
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
