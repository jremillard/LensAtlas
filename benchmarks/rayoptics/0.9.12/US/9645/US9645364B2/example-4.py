"""US9645364B2/example-4: wide-angle lens, 9 elements, 1 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.2695, 0.362, (2.001, 29.13)),  # 1
    (3.9063, 1.4534, None),
    (8.2551, 0.2877, (1.7725, 49.6)),
    (2.3345, 1.621, None),
    (-36.767, 0.2877, (1.59349, 67)),  # 5
    (3.07, 1.5382, None),
    (5.3464, 1.7259, (1.85478, 24.8)),
    (-5.9516, 0.3684, None),
    (-4.4423, 1.6555, (1.54072, 47.23)),
    (7.4541, 0.0602, None),  # 10
    (0.0, 0.038, None),  # 11: stop
    (5.6561, 1.2398, (1.437, 95.1)),
    (-1.1961, 0.5234, (1.84666, 23.78)),
    (-1.8749, 0.1209, None),
    (3.5117, 1.0061, (1.84666, 23.78)),  # 15
    (1.7785, 2.0944, (1.618, 63.33)),
    (-20.3091, 0.1798, None),
    (0.0, 0.5394, (1.5168, 64.2)),
    (0.0, 1.5008, None),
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
