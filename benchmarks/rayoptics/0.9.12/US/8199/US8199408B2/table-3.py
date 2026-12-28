"""US8199408B2/table-3: microscope objective, 15 elements, 5.013 mm, NA 1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11.5299

ROWS = [  # radius (0 is flat), thickness, index
    (9.47184, 3.1, 1.83481),  # 1
    (36.64293, 4.077, 1.56384),
    (4.90844, 3.623, None),
    (-5.56244, 5.511, 1.56384),
    (50.0, 4.1, 1.43425),  # 5
    (-7.68165, 0.15, None),
    (-10.84608, 1.0, 1.816),
    (22.50935, 6.2, 1.43385),
    (-10.76207, 0.15, None),
    (16.52039, 8.1, 1.43385),  # 10
    (-11.70822, 1.0, 1.816),
    (-41.25503, 1.1, None),
    (18.27314, 7.0, 1.43385),
    (-20.0337, 1.0, 1.816),
    (-37.39913, 0.15, None),  # 15
    (16.91853, 8.0, 1.49782),
    (-11.51758, 1.0, 1.51742),
    (-451.83977, 0.15, None),
    (6.82271, 2.9, 1.5924),
    (8.24295, 0.1, None),  # 20
    (3.94616, 3.739, 1.83481),
    (2.0, 0.6, 1.4585),
    (100.0, 0.6, 1.33249),
    (0.0, 0.17, 1.52216),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
