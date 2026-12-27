"""US9405106B2/example-3: camera lens, 14 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.606922, 0.18842, (1.72916, 54.68)),  # 1
    (8.157619, 0.00239, None),
    (0.90967, 0.18353, (1.7245, 28.78)),
    (0.519612, 0.13567, None),
    (1.181706, 0.04761, (1.48001, 83.08)),  # 5
    (0.421895, 0.04995, None),
    (0.50616, 0.1516, (1.8, 25)),
    (0.679785, 0.06204, None),
    (4.061691, 0.05309, (1.48, 83.08)),
    (0.507099, 0.12176, None),  # 10
    (-0.582935, 0.11466, (1.70251, 54.92)),
    (-0.435007, 0.01191, None),
    (-0.406533, 0.12964, (1.83, 34.14)),
    (-0.720882, 0.00238, None),
    (1.196528, 0.38108, (1.497, 81.54)),  # 15
    (-0.493049, 0.04761, (1.73839, 42.49)),
    (-0.675628, 0.11901, None),
    (0.0, 0.37775, None),  # 18: stop
    (-14.814242, 0.15512, (1.497, 81.54)),
    (-0.555557, 0.03571, (1.82999, 45)),  # 20
    (-1.022284, 0.35361, None),
    (1.49705, 0.09801, (1.497, 81.54)),
    (19.332403, 0.04802, None),
    (1.942221, 0.0357, (1.84999, 43)),
    (0.893047, 0.27221, None),  # 25
    (1.114884, 0.21033, (1.74277, 47.94)),
    (-8.073153, 0.23802, None),
    (0.0, 0.05475, (1.51633, 64.14)),
    (0.0, 0.38402, None),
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
