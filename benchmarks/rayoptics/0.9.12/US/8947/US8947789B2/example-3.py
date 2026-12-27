"""US8947789B2/example-3: camera lens, 6 elements, 1.091 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.091 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.0, 0.4, (1.882998, 40.8)),  # 1
    (0.695, 0.308, None),
    (6.463, 0.35, (1.834807, 42.71)),
    (1.25, 1.0, (1.647689, 33.79)),
    (0.0, 0.0, None),  # 5
    (0.4, 0.035, None),  # 6: stop
    (0.0, 0.882, (1.696803, 55.6)),
    (-1.508, 0.3, None),
    (4.141, 0.35, (1.92286, 18.9)),
    (1.32, 1.3, (1.740999, 52.64)),  # 10
    (-3.267, 0.43, None),
    (0.0, 3.0, (1.559196, 53.9)),
    (0.0, 0.3, (1.516329, 64.1)),
    (0.0, -0.113841, None),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
