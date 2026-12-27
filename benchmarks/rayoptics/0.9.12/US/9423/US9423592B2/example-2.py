"""US9423592B2/example-2: telephoto lens, 11 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.0017, 7.47, (1.58913, 61.14)),  # 1
    (-552.9237, 0.07, None),
    (45.1294, 5.92, (1.497, 81.54)),
    (95.9944, 3.24, None),
    (703.2845, 2.26, (1.51742, 52.43)),  # 5
    (26.8669, 9.65, (1.497, 81.54)),
    (118.46, 0.07, None),
    (34.6741, 2.23, (1.6398, 34.46)),
    (24.9221, 7.88, None),
    (0.0, 5.89, None),  # 10: stop
    (-53.819, 2.24, (1.48749, 70.23)),
    (20.4388, 9.82, (1.497, 81.54)),
    (-81.548, 2.99, None),
    (83.259, 11.13, (1.58913, 61.14)),
    (-133.8019, 2.97, None),  # 15
    (33.4093, 4.72, (1.92286, 20.88)),
    (20.8144, 4.45, None),
    (-61.3653, 1.48, (1.497, 81.54)),
    (36.7624, 3.43, None),
    (35.5866, 3.94, (1.8044, 39.59)),  # 20
    (-140.2811, 21.14, None),
    (0.0, 1.71, (1.51633, 64.14)),
    (0.0, 3.68, None),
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
