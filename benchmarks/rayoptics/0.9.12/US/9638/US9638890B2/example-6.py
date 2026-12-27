"""US9638890B2/example-6: wide-angle lens, 10 elements, 4.121 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 4.121 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.11452, 2.837, (1.51633, 64.14)),  # 1
    (127.231, 0.1, None),
    (15.81414, 1.253, (1.84666, 23.78)),
    (5.60824, 3.883, None),
    (-28.52275, 3.977, (1.6228, 57.05)),  # 5
    (7.17645, 2.211, None),
    (36.23205, 3.01, (1.618, 63.33)),
    (7.53791, 4.294, (1.8061, 33.27)),
    (-18.38807, 1.67, None),
    (0.0, 5.423, None),  # 10: stop
    (228.45717, 3.346, (1.48749, 70.24)),
    (-6.09012, 0.8, (1.84666, 23.78)),
    (-13.17053, 0.2, None),
    (18.0038, 2.865, (1.71299, 53.87)),
    (-25.24241, 0.1, None),  # 15
    (11.27333, 0.81, (1.90366, 31.31)),
    (5.88952, 3.783, (1.497, 81.54)),
    (0.0, 5.0, None),
    (0.0, 0.9, (1.51633, 64.14)),
    (0.0, 2.401, None),  # 20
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
