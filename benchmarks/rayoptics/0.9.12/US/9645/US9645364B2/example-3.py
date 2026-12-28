"""US9645364B2/example-3: wide-angle lens, 10 elements, 1 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.715, 0.5788, (1.90366, 31.31)),  # 1
    (3.5608, 1.3343, None),
    (8.8901, 0.2861, (1.85026, 32.27)),
    (2.465, 1.6807, None),
    (-6.3968, 0.371, (1.618, 63.33)),  # 5
    (4.1489, 1.0731, None),
    (16.2728, 1.4308, (1.80518, 25.42)),
    (-8.7085, 0.0361, None),
    (7.6986, 1.0062, (1.8061, 40.93)),
    (-7.6986, 0.9406, None),  # 10
    (-5.3978, 0.5364, (1.6968, 55.53)),
    (25.4152, 0.6392, None),
    (0.0, 0.0358, None),  # 13: stop
    (5.0061, 1.1868, (1.437, 95.1)),
    (-1.4716, 0.0358, None),  # 15
    (-1.4143, 0.5365, (1.84666, 23.78)),
    (-2.1751, 0.0715, None),
    (4.3163, 0.9548, (1.84666, 23.78)),
    (1.767, 1.0731, (1.618, 63.33)),
    (-9.6984, 0.1788, None),  # 20
    (0.0, 0.5365, (1.5168, 64.2)),
    (0.0, 1.8807, None),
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
