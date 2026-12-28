"""US9645364B2/example-2: wide-angle lens, 11 elements, 1 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.1047, 0.7055, (1.90366, 31.31)),  # 1
    (3.4197, 1.3197, None),
    (9.2525, 0.2864, (1.85026, 32.27)),
    (2.3784, 1.5137, None),
    (-8.5657, 0.2863, (1.618, 63.33)),  # 5
    (4.061, 0.5243, None),
    (22.9665, 0.9248, (1.51633, 64.14)),
    (11.2072, 0.9183, (1.84666, 23.78)),
    (-11.0359, 0.0358, None),
    (6.9645, 1.0738, (1.834, 37.16)),  # 10
    (-6.9645, 0.7224, None),
    (-6.1731, 0.2882, (1.7725, 49.6)),
    (79.6172, 0.8616, None),
    (0.0, 0.0577, None),  # 14: stop
    (8.68, 1.0751, (1.437, 95.1)),  # 15
    (-1.164, 0.5369, (1.84666, 23.78)),
    (-1.8402, 0.0716, None),
    (4.0571, 1.0204, (1.84666, 23.78)),
    (1.72, 1.0738, (1.618, 63.33)),
    (-17.9633, 0.179, None),  # 20
    (0.0, 0.5369, (1.5168, 64.2)),
    (0.0, 1.7307, None),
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
