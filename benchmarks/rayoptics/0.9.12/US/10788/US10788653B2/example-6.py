"""US10788653B2/example-6: camera lens, 6 elements, 25.512 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 25.512 / 2.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.805, None),  # 1: stop
    (-10.09399, 1.025, (1.57927, 40.14)),
    (32.03424, 1.204, None),
    (-56.97976, 2.527, (1.8218, 45.82)),
    (-16.50326, 0.2, None),  # 5
    (35.91542, 3.578, (1.702, 56.4)),
    (-25.72621, 0.2, None),
    (30.30771, 4.873, (1.60298, 61.04)),
    (-39.17185, 5.293, None),
    (-65.61842, 1.0, (1.82407, 23.83)),  # 10
    (13.0888, 9.775, None),
    (70.4042, 3.235, (1.85, 41.31)),
    (-28.01034, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.86, None),  # 15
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
