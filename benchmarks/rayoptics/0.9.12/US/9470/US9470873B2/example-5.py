"""US9470873B2/example-5: camera lens, 15 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.33402, 0.1711, (1.83481, 42.73)),  # 1
    (-48.93901, 0.0069, None),
    (1.55268, 0.0759, (1.497, 81.54)),
    (0.68495, 0.3327, None),
    (-2.12081, 0.0517, (1.84661, 23.78)),  # 5
    (1.21855, 0.3347, None),
    (-2.70673, 0.2152, (1.90366, 31.32)),
    (-1.47883, 0.1355, None),
    (1.40344, 0.1655, (1.90366, 31.32)),
    (92.44075, 0.2028, None),  # 10
    (-10.94866, 0.0517, (1.57501, 41.5)),
    (1.82655, 0.1391, None),
    (-1.30215, 0.0533, (1.84661, 23.78)),
    (-3.5851, 0.1054, (1.497, 81.54)),
    (-1.70774, 0.0069, None),  # 15
    (-10.07788, 0.1179, (1.84661, 23.78)),
    (-1.65891, 0.0793, None),
    (0.0, 0.2299, None),  # 18: stop
    (3.24109, 0.0842, (1.804, 46.57)),
    (-15.80457, 0.2405, None),  # 20
    (11.06169, 0.0414, (1.62588, 35.7)),
    (1.15339, 0.0512, None),
    (2.78348, 0.3185, (1.497, 81.54)),
    (-0.64664, 0.0939, (1.84661, 23.78)),
    (-1.39621, 0.0069, None),  # 25
    (-13.11757, 0.0727, (1.57099, 50.8)),
    (-3.33589, 0.376, None),
    (-257.55638, 0.1632, (1.58913, 61.14)),
    (-1.45735, 0.8768, None),
    (0.0, 0.0793, (1.51633, 64.14)),  # 30
    (0.0, 0.2759, None),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))
