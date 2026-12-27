"""US12541088B2/table-17: camera lens, 7 elements, 1 mm, f/5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 5.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2229, (1.768, 71.7)),  # 1
    (0.0, 0.1783, None),
    (3.0739, 0.2853, (1.90043, 37.37)),
    (0.9405, 0.2585, None),
    (0.0, 0.4689, (1.88299, 40.78)),  # 5
    (0.0, 0.015, None),
    (0.0, 0.5321, (1.88299, 40.78)),
    (0.0, 0.7461, (1.88299, 40.78)),
    (0.0, 0.5616, (1.88299, 40.78)),
    (0.0, 0.0312, None),  # 10: stop
    (0.0, 0.5081, (2.00069, 25.46)),
    (-3.4741, 0.5438, None),
    (1.6947, 0.6686, (1.5168, 64.2)),
    (-1.6947, 0.3388, (1.673, 38.26)),
    (1.9871, 0.1694, None),  # 15
    (0.0, 0.7399, (1.72916, 54.68)),
    (-1.8971, 0.0891, None),
    (2.7039, 0.7934, (1.772, 49.98)),
    (-2.7039, 0.2585, (1.89286, 20.36)),
    (0.0, 0.3331, None),  # 20
    (0.0, 1.6938, (2.001, 29.13)),
    (0.0, -0.024269, None),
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
