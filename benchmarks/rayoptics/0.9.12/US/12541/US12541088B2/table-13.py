"""US12541088B2/table-13: camera lens, 7 elements, 1 mm, f/5.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 5.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2136, (1.768, 71.7)),  # 1
    (0.0, 0.1709, None),
    (3.637, 0.2392, (2.0509, 26.94)),
    (1.0039, 0.2136, None),
    (0.0, 0.4075, (2.001, 29.13)),  # 5
    (0.0, 0.0142, None),
    (0.0, 0.5136, (2.001, 29.13)),
    (0.0, 0.7016, (2.001, 29.13)),
    (0.0, 0.5126, (2.001, 29.13)),
    (0.0, 0.0299, None),  # 10: stop
    (24.3553, 0.4955, (2.1042, 17.02)),
    (-3.8839, 0.4272, None),
    (2.3785, 0.8202, (1.804, 46.53)),
    (-2.3785, 0.2891, (1.89286, 20.36)),
    (1.9044, 0.1196, None),  # 15
    (-85.572, 0.6408, (1.90043, 37.37)),
    (-1.8181, 0.0854, None),
    (0.0, 0.2648, (1.72825, 28.46)),
    (1.7045, 0.6835, (1.804, 46.53)),
    (-4.2735, 0.3445, None),  # 20
    (0.0, 1.6233, (1.55919, 53.9)),
    (0.0, -0.025324, None),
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
