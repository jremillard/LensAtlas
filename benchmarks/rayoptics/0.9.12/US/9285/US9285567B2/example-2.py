"""US9285567B2/example-2: wide-angle lens, 9 elements, 1.951 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.951 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.87181, 1.0, (1.7725, 49.6)),  # 1
    (6.9526, 3.315, None),
    (39.06166, 2.0, (1.58913, 61.14)),
    (3.46891, 2.541, None),
    (7.97155, 0.713, (1.58913, 61.14)),  # 5
    (2.72836, 0.9, None),
    (8.03777, 2.833, (1.90366, 31.32)),
    (-8.03777, 2.26, (1.58913, 61.14)),
    (-3.95128, 0.1, None),
    (0.0, 0.1, None),  # 10: stop
    (6.06997, 2.11, (1.58913, 61.14)),
    (-2.97518, 0.6, (1.84666, 23.78)),
    (6.066, 0.302, None),
    (0.0, 2.0, (1.71299, 53.87)),
    (-5.50235, 0.1, None),  # 15
    (9.59296, 1.9, (1.7725, 49.6)),
    (0.0, 0.5, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 20
    (0.0, 0.628, None),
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
