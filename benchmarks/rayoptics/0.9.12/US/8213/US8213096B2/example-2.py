"""US8213096B2/example-2: camera lens, 11 elements, 34.71 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 34.71 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (162.044, 2.42, (1.75519, 27.5)),  # 1
    (1370.158, 0.2, None),
    (26.391, 4.47, (1.497, 81.6)),
    (301.416, 0.2, None),
    (25.288, 4.9, (1.618, 63.3)),  # 5
    (56.743, 2.35, None),
    (95.884, 5.0, (1.72046, 34.7)),
    (10.288, 6.88, None),
    (0.0, 1.0, None),  # 9: stop
    (-12.618, 2.0, (1.51633, 64.1)),  # 10
    (47.187, 10.54, (1.497, 81.6)),
    (-17.789, 3.25, None),
    (67.659, 2.0, (1.48749, 70.2)),
    (31.752, 8.62, (1.43857, 95)),
    (-27.667, 0.73, None),  # 15
    (29.79, 8.88, (1.497, 81.6)),
    (-1942.561, 1.58, None),
    (36.22, 10.17, (1.497, 81.6)),
    (-27.002, 1.5, (1.7495, 35.3)),
    (60.029, 7.0, None),  # 20
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 2.4, None),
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
