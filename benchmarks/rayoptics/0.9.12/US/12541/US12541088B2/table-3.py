"""US12541088B2/table-3: camera lens, 7 elements, 1 mm, f/5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 5.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2147, (1.768, 71.7)),  # 1
    (0.0, 0.1717, None),
    (2.9606, 0.2748, (1.90043, 37.37)),
    (0.9059, 0.249, None),
    (0.0, 0.4096, (2.001, 29.13)),  # 5
    (0.0, 0.0142, None),
    (0.0, 0.5162, (2.001, 29.13)),
    (0.0, 0.7051, (2.001, 29.13)),
    (0.0, 0.5152, (2.001, 29.13)),
    (0.0, 0.0301, None),  # 10: stop
    (0.0, 0.4894, (2.00069, 25.46)),
    (-3.3461, 0.5238, None),
    (1.6323, 0.644, (1.5168, 64.2)),
    (-1.6323, 0.3263, (1.673, 38.26)),
    (1.9139, 0.1631, None),  # 15
    (0.0, 0.7127, (1.72916, 54.68)),
    (-1.8272, 0.0859, None),
    (2.6042, 0.7642, (1.772, 49.98)),
    (-2.6042, 0.249, (1.89286, 20.36)),
    (0.0, 0.3664, None),  # 20
    (0.0, 1.6314, (2.001, 29.13)),
    (0.0, -0.025222, None),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
