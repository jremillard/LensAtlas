"""US11480762B2/table-6: infrared lens, 8 elements, 25 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 900.0  # nm
STOP = 10
EPD = 25 / 1.4

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (-56.847, 2.0, 1.73608),  # 1
    (33.615, 9.84, None),
    (-179.533, 4.0, 1.73608),
    (-41.925, 1.66, None),
    (32.476, 7.0, 1.82807),  # 5
    (-137.793, 0.5, None),
    (19.667, 6.26, 1.73608),
    (375.032, 3.0, 1.8843),
    (16.055, 3.33, None),
    (0.0, 2.04, None),  # 10: stop
    (-29.993, 2.0, 1.8843),
    (25.595, 1.85, None),
    (75.691, 5.0, 1.73608),
    (-25.1, 1.0, None),
    (24.862, 5.0, 1.73608),  # 15
    (-262.584, 12.5, None),
    (0.0, 1.0, 1.45175),
    (0.0, 2.5, None),
    (0.0, 0.5, 1.45175),
    (0.0, 2.0, None),  # 20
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
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
