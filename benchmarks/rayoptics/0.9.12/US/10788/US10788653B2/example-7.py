"""US10788653B2/example-7: telephoto lens, 10 elements, 48.509 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 48.509 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.19932, 5.289, (1.71833, 32.38)),  # 1
    (-1096.63098, 0.2, None),
    (20.75365, 3.808, (1.59522, 67.73)),
    (34.84796, 1.078, (1.51999, 64.23)),
    (11.96163, 5.094, None),  # 5
    (0.0, 5.861, None),  # 6: stop
    (-13.46203, 3.719, (1.77171, 27.93)),
    (51.61499, 6.01, (1.59522, 67.73)),
    (-17.97847, 3.024, None),
    (25135.4067, 6.0, (1.80618, 47.38)),  # 10
    (-32.0255, 0.2, None),
    (30.89268, 2.853, (1.74995, 53.01)),
    (325.22326, 2.407, None),
    (78.6969, 1.0, (1.98929, 23.17)),
    (15.24617, 4.344, None),  # 15
    (54.18708, 6.0, (2.00001, 15)),
    (-335.09932, 8.722, None),
    (-22.57582, 6.0, (1.80853, 36.27)),
    (-18.306, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 20
    (0.0, 7.743, None),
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
