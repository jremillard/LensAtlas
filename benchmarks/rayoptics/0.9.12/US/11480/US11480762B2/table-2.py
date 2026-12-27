"""US11480762B2/table-2: camera lens, 7 elements, 25.04 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 25.04 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-76.911, 2.3, (1.49126, 41.4)),  # 1
    (20.531, 10.25, None),
    (35.884, 6.5, (1.86397, 30.3)),
    (-60.357, 0.5, None),
    (20.897, 7.0, (1.73608, 42.4)),  # 5
    (-194.71, 3.0, (1.8843, 20.4)),
    (23.39, 3.16, None),
    (0.0, 2.26, None),  # 8: stop
    (-34.145, 2.0, (1.8843, 20.4)),
    (23.383, 2.14, None),  # 10
    (111.228, 5.0, (1.73608, 42.4)),
    (-23.225, 0.5, None),
    (22.008, 5.0, (1.73608, 42.4)),
    (470.761, 12.39, None),
    (0.0, 1.0, (1.45175, 23.6)),  # 15
    (0.0, 2.5, None),
    (0.0, 0.5, (1.45175, 23.6)),
    (0.0, 1.97, None),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
print(json.dumps(out))
