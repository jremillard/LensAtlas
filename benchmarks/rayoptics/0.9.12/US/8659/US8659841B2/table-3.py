"""US8659841B2/table-3: wide-angle lens, 6 elements, 3.22 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.22 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.501, 0.88, (1.8042, 46.5)),  # 1
    (7.3, 3.93, None),
    (16.0, 0.88, (1.6968, 55.5)),
    (4.744, 5.51, None),
    (36.168, 7.25, (1.80518, 25.5)),  # 5
    (-11.006, 1.75, None),
    (0.0, 2.143, None),  # 7: stop
    (-16.684, 1.42, (1.78472, 25.7)),
    (3.592, 3.9, (1.744, 44.9)),
    (-14.059, 0.1, None),  # 10
    (12.803, 2.35, (1.6968, 55.5)),
    (-29.0, 8.0, None),
    (0.0, 1.05, (1.5168, 64.2)),
    (0.0, 0.50022, None),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
