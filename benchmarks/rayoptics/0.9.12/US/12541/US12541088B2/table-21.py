"""US12541088B2/table-21: camera lens, 8 elements, 1 mm, f/5.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 5.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2136, (1.768, 71.7)),  # 1
    (0.0, 0.1709, None),
    (2.946, 0.2734, (1.90043, 37.37)),
    (0.9014, 0.2478, None),
    (0.0, 0.4075, (2.001, 29.13)),  # 5
    (0.0, 0.0142, None),
    (0.0, 0.5136, (2.001, 29.13)),
    (0.0, 0.7016, (2.001, 29.13)),
    (0.0, 0.5126, (2.001, 29.13)),
    (0.0, 0.0299, None),  # 10: stop
    (0.0, 0.4956, (2.00069, 25.46)),
    (-3.3296, 0.487, None),
    (1.6242, 0.6066, (1.5168, 64.2)),
    (-1.6242, 0.2563, (1.673, 38.26)),
    (1.9045, 0.1623, None),  # 15
    (-8.262, 0.5554, (1.75914, 52.09)),
    (-1.068, 0.2563, (1.72916, 43.22)),
    (-1.7399, 0.0854, None),
    (2.5914, 0.9483, (1.772, 49.98)),
    (-2.5914, 0.2734, (1.89286, 20.36)),  # 20
    (0.0, 0.3652, None),
    (0.0, 1.6234, (2.001, 29.13)),
    (0.0, -0.02536, None),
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
