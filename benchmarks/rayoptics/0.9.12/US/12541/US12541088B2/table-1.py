"""US12541088B2/table-1: camera lens, 7 elements, 1 mm, f/6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 6.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2048, (1.768, 71.7)),  # 1
    (0.0, 0.1638, None),
    (4.2709, 0.2375, (1.88299, 40.78)),
    (0.9212, 0.2211, None),
    (0.0, 0.3907, (2.001, 29.13)),  # 5
    (0.0, 0.0136, None),
    (0.0, 0.4916, (2.001, 29.13)),
    (0.0, 0.6731, (2.001, 29.13)),
    (0.0, 0.4918, (2.001, 29.13)),
    (0.0, 0.0287, None),  # 10: stop
    (0.0, 0.516, (2.0509, 26.94)),
    (-3.3231, 0.475, None),
    (-2.8708, 0.6552, (1.62299, 58.16)),
    (-0.9212, 0.303, (1.88299, 40.78)),
    (-1.5565, 0.0819, None),  # 15
    (0.0, 0.5651, (1.43875, 94.66)),
    (-1.8988, 0.0819, None),
    (2.3406, 0.647, (1.694, 56.29)),
    (-2.3406, 0.2457, (2.0509, 26.94)),
    (7.4399, 0.823, None),  # 20
    (0.0, 1.5562, (1.88299, 40.78)),
    (0.0, -0.026422, None),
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
