"""US12541088B2/table-7: camera lens, 7 elements, 1 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 5.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2018, (1.768, 71.7)),  # 1
    (0.0, 0.1614, None),
    (4.2121, 0.2341, (1.90043, 37.37)),
    (0.908, 0.2187, None),
    (0.0, 0.385, (2.0509, 26.94)),  # 5
    (0.0, 0.0134, None),
    (0.0, 0.4852, (2.0509, 26.94)),
    (0.0, 0.6628, (2.0509, 26.94)),
    (0.0, 0.4842, (2.0509, 26.94)),
    (0.0, 0.0282, None),  # 10: stop
    (0.0, 0.5165, (2.1042, 17.02)),
    (-3.2759, 0.544, None),
    (-4.388, 0.686, (1.62299, 58.16)),
    (-0.7691, 0.234, (1.89286, 20.36)),
    (-1.3405, 0.0807, None),  # 15
    (9.705, 0.6215, (1.48749, 70.24)),
    (-4.497, 0.0807, None),
    (-817.1592, 0.2904, (1.62004, 36.26)),
    (2.5754, 0.6051, (1.755, 52.32)),
    (-13.4127, 0.8639, None),  # 20
    (0.0, 1.5334, (2.001, 29.13)),
    (0.0, -0.026756, None),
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
