"""US10690893B2/example-4: camera lens, 6 elements, 8.384 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.384 / 2.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.9235, 2.0, (1.84999, 43)),  # 1
    (5.53636, 3.211, None),
    (-229.19617, 4.0, (1.68117, 34.06)),
    (9.90439, 1.082, None),
    (31.73499, 8.443, (1.53726, 56.41)),  # 5
    (-8.49124, 3.101, None),
    (0.0, 10.084, None),  # 7: stop
    (376.68267, 6.291, (1.59522, 67.73)),
    (-21.9451, 8.48, None),
    (23.81866, 4.878, (1.62358, 60.25)),  # 10
    (-13.45204, 0.2, None),
    (-12.93746, 1.253, (1.95906, 17.47)),
    (-30.44913, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 5.345, None),  # 15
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
