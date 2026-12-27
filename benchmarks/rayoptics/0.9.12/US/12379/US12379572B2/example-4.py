"""US12379572B2/example-4: telephoto lens, 13 elements, 581.587 mm, f/6.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 581.587 / 6.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (279.84919, 5.87, (1.48749, 70.44)),  # 1
    (0.0, 59.296, None),
    (358.02786, 3.644, (1.48749, 70.44)),
    (0.0, 62.5, None),
    (111.41414, 7.583, (1.437, 95.1)),  # 5
    (-466.45152, 3.01, (1.61293, 36.96)),
    (156.05625, 25.0, None),
    (48.53881, 3.548, (1.437, 95.1)),
    (61.41312, 1.01, (1.64769, 33.84)),
    (48.05859, 87.128, None),  # 10
    (111.80283, 3.146, (1.48749, 70.44)),
    (0.0, 1.288, None),
    (157.75606, 3.664, (1.86966, 20.02)),
    (-78.91325, 0.971, (1.54814, 45.78)),
    (72.99165, 3.895, None),  # 15
    (-84.0455, 1.5, (1.834, 37.21)),
    (139.94635, 25.0, None),
    (493.43235, 3.988, (1.84666, 23.78)),
    (95.2857, 4.004, (1.56883, 56.36)),
    (-89.07717, 20.908, None),  # 20
    (0.0, 89.143, None),  # 21: stop
    (117.64207, 1.344, (1.61293, 36.96)),
    (140.04873, 57.314, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 2.304, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
