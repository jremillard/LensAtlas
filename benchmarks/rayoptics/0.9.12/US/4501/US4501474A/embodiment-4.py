"""US4501474A/embodiment-4: microscope objective, 8 elements, 0.878 mm, NA 0.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.12292

ROWS = [  # radius (0 is flat), thickness, index
    (0.1355, 0.0476, 1.497),  # 1
    (-0.4139, 0.0146, 1.697),
    (-3.1426, 0.0024, None),
    (0.1041, 0.0122, 1.74),
    (0.0672, 0.0646, 1.497),  # 5
    (0.0827, 0.0319, None),
    (-0.097, 0.0122, 1.6583),
    (0.0558, 0.0419, 1.5927),
    (-0.4993, 0.2005, None),
    (-0.1192, 0.0188, 1.51118),  # 10
    (-0.1995, 0.0478, None),
    (0.4113, 0.0319, 1.762),
    (-0.383, 0.06592, None),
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
print(json.dumps(out))
