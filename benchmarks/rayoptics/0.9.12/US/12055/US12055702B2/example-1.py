"""US12055702B2/example-1: wide-angle lens, 7 elements, 1 mm, f/5.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 5.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4151, (1.883, 40.95)),  # 1
    (0.861, 0.3459, None),
    (0.0, 0.9685, (1.80518, 25.46)),
    (-1.2578, 0.8185, (1.59522, 67.73)),
    (-1.5718, 0.2591, None),  # 5
    (0.0, 0.0484, None),  # 6: stop
    (0.0, 0.4151, (1.95375, 32.32)),
    (1.4564, 1.2867, (1.497, 81.61)),
    (-1.4564, 0.1384, None),
    (0.0, 0.9685, (2.001, 29.13)),  # 10
    (-1.667, 0.3597, (1.94595, 17.98)),
    (-4.0092, 0.4987, None),
    (0.0, 3.0093, (1.5592, 53.92)),
    (0.0, -0.092071, None),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))
