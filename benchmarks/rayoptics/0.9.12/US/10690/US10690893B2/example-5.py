"""US10690893B2/example-5: camera lens, 6 elements, 11.792 mm, f/2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 11.792 / 2.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.89012, 3.963, (1.74973, 53.03)),  # 1
    (5.98656, 7.215, None),
    (-15.44849, 2.754, (1.85, 22.5)),
    (14.52154, 3.464, (1.85, 30.08)),
    (-11.20047, 3.727, None),  # 5
    (0.0, 8.066, None),  # 6: stop
    (254.13045, 6.176, (1.59522, 67.73)),
    (-26.22255, 11.914, None),
    (31.53699, 4.2, (1.7674, 51.26)),
    (-15.72009, 0.54, None),  # 10
    (-14.06175, 1.0, (1.95906, 17.47)),
    (-34.20829, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 5.36, None),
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
