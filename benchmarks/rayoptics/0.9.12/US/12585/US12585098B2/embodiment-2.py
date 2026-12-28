"""US12585098B2/embodiment-2: microscope objective, 12 elements, 190 mm, NA 0.025. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 9.5

ROWS = [  # radius (0 is flat), thickness, index
    (15.579, 2.175, 1.497),  # 1
    (-255.11, 0.25, None),
    (34.675, 1.788, 1.497),
    (-37.361, 0.801, None),
    (-31.214, 1.0, 1.816),  # 5
    (40.589, 1.868, None),
    (0.0, 14.943, None),
    (-41.147, 1.0, 1.816),
    (18.33, 0.529, None),
    (20.663, 2.43, 1.6201),  # 10
    (-9.202, 0.54, None),
    (-8.51, 1.0, 1.816),
    (-20.929, 24.793, None),
    (19.82, 1.0, 1.816),
    (12.108, 7.735, None),  # 15
    (-16.461, 1.0, 1.816),
    (147.48, 2.548, None),
    (27.444, 2.509, 1.4378),
    (111.858, 0.25, None),
    (77.849, 1.0, 1.816),  # 20
    (31.795, 1.619, None),
    (76.185, 7.139, 1.5046),
    (-16.93, 0.25, None),
    (-400.0, 2.871, 1.6201),
    (-42.15, 21.0, None),  # 25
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
