"""US8213096B2/example-7: camera lens, 11 elements, 50 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 50 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.055, 2.82, (1.74949, 35.3)),  # 1
    (125.846, 0.2, None),
    (18.617, 4.49, (1.43875, 95)),
    (-930.122, 0.59, None),
    (35.289, 2.33, (1.58913, 61.1)),  # 5
    (45.773, 2.61, None),
    (-279.675, 5.0, (1.72046, 34.7)),
    (10.869, 4.98, None),
    (0.0, 1.0, None),  # 9: stop
    (-14.762, 2.0, (1.48749, 70.2)),  # 10
    (14.547, 8.3, (1.497, 81.6)),
    (-22.939, 5.17, None),
    (53.232, 2.0, (1.48749, 70.2)),
    (30.445, 6.29, (1.43875, 95)),
    (-35.46, 1.0, None),  # 15
    (90.0, 6.06, (1.497, 81.6)),
    (-44.216, 6.95, None),
    (53.978, 5.6, (1.497, 81.6)),
    (-16.502, 1.5, (1.603, 65.4)),
    (66.412, 5.0, None),  # 20
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 11.79, None),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
