"""US10816759B2/example-1: camera lens, 6 elements, 5.03 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.03 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.4995, 0.8, (1.651, 56.24)),  # 1
    (3.6028, 2.4528, None),
    (-76.9928, 1.9551, (1.83481, 42.72)),
    (-13.1166, 0.15, None),
    (5.4057, 3.0, (2.001, 29.13)),  # 5
    (-13.9521, 0.2, None),
    (0.0, 0.2, None),  # 7: stop
    (-9.2839, 0.6, (2.1042, 17.02)),
    (4.8094, 0.42, None),
    (0.0, 2.2, (1.883, 40.76)),  # 10
    (-6.234, 0.15, None),
    (7.6932, 2.2102, (1.6993, 51.11)),
    (0.0, 3.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.4946, None),  # 15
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
