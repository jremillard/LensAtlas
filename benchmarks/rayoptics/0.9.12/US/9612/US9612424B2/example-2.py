"""US9612424B2/example-2: camera lens, 16 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.693126, 0.2534, (1.71299, 53.87)),  # 1
    (19.942578, 0.008, None),
    (2.360785, 0.0881, (1.618, 63.33)),
    (0.851096, 0.4962, None),
    (2.27808, 0.064, (1.59522, 67.74)),  # 5
    (1.059824, 0.3739, None),
    (-0.971602, 0.058, (1.80809, 22.76)),
    (7.419291, 0.1345, None),
    (-87.481333, 0.2841, (1.883, 40.76)),
    (-1.266124, 0.008, None),  # 10
    (2.255727, 0.2103, (1.84661, 23.78)),
    (-16.55395, 0.3833, None),
    (1.898081, 0.2886, (1.56908, 71.3)),
    (-1.033001, 0.048, (1.53172, 48.84)),
    (1.224501, 0.2491, None),  # 15
    (0.0, 0.2635, None),  # 16: stop
    (17.615806, 0.1133, (1.84661, 23.78)),
    (-5.172735, 0.0517, None),
    (-6.73554, 0.056, (1.883, 40.76)),
    (0.995333, 0.265, (1.603, 65.44)),  # 20
    (-1.620938, 0.0812, None),
    (-0.843662, 0.048, (1.8, 29.84)),
    (-1.181843, 0.008, None),
    (-332.532646, 0.3624, (1.497, 81.54)),
    (-0.785537, 0.0721, (1.84661, 23.78)),  # 25
    (-1.214192, 0.008, None),
    (2147.483648, 0.2521, (1.883, 40.76)),
    (-1.620612, 0.008, None),
    (-2.226231, 0.06, (1.62004, 36.26)),
    (-4.752005, 0.2001, None),  # 30
    (0.0, 0.0921, (1.51633, 64.14)),
    (0.0, 1.1201, None),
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
print(json.dumps(out))
