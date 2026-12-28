"""US4208099A/embodiment-2: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2113, 0.3427, 1.6134),  # 1
    (-2.1142, 0.9361, 1.74077),
    (-1.9044, 4.0669, None),
    (4.0145, 0.6391, 1.497),
    (-2.2709, 0.2458, 1.80518),  # 5
    (-61.0911, 0.0344, None),
    (2.9691, 0.9712, 1.497),
    (-1.8277, 0.3532, 1.52682),
    (80.9474, 0.0246, None),
    (1.859, 0.7707, 1.497),  # 10
    (22.5264, 0.0246, None),
    (1.0741, 1.1615, 1.78472),
    (0.6378, 0.1654, None),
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
