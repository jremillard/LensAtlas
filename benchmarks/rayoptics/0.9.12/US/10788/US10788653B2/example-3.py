"""US10788653B2/example-3: telephoto lens, 11 elements, 48.504 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 48.504 / 2.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.93229, 4.641, (1.56585, 42.65)),  # 1
    (533.63772, 0.2, None),
    (20.1795, 2.904, (1.69228, 56.89)),
    (44.42156, 1.01, (1.54934, 55.62)),
    (11.03562, 5.417, None),  # 5
    (0.0, 6.563, None),  # 6: stop
    (-11.3307, 3.643, (1.8049, 32.24)),
    (119.54281, 4.318, (1.497, 81.54)),
    (-18.5293, 1.061, None),
    (-119.93787, 3.929, (1.59522, 67.73)),  # 10
    (-18.43767, 0.2, None),
    (86.60998, 2.464, (1.70508, 56.25)),
    (-99.34469, 0.2, None),
    (31.56318, 2.578, (1.70483, 56.26)),
    (120.87796, 2.432, None),  # 15
    (53.75975, 1.0, (1.90366, 31.31)),
    (13.86273, 4.525, None),
    (108.54421, 2.47, (1.95906, 17.47)),
    (-117.86384, 11.379, None),
    (-22.5728, 6.0, (1.74697, 53.3)),  # 20
    (-17.35146, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 7.432, None),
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
