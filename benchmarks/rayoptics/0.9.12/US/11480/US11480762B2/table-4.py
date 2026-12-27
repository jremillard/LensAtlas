"""US11480762B2/table-4: camera lens, 8 elements, 25 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 25 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-186.573, 2.0, (1.73608, 42.4)),  # 1
    (26.486, 13.13, None),
    (75.241, 4.74, (1.73608, 42.4)),
    (-101.659, 0.5, None),
    (37.021, 5.36, (1.82807, 30)),  # 5
    (-186.219, 0.5, None),
    (19.266, 6.08, (1.73608, 42.4)),
    (154.793, 3.0, (1.8843, 20.4)),
    (14.729, 4.28, None),
    (0.0, 2.11, None),  # 10: stop
    (-34.878, 2.0, (1.8843, 20.4)),
    (24.711, 1.96, None),
    (75.789, 4.29, (1.73608, 42.4)),
    (-25.811, 0.43, None),
    (23.458, 4.37, (1.73608, 42.4)),  # 15
    (-391.973, 12.27, None),
    (0.0, 1.0, (1.45175, 23.6)),
    (0.0, 2.5, None),
    (0.0, 0.5, (1.45175, 23.6)),
    (0.0, 1.98, None),  # 20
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
