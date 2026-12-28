"""US7199938B2/embodiment-6: microscope objective, 14 elements, 1.8 mm, NA 1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.076

ROWS = [  # radius (0 is flat), thickness, index
    (6.6332, 2.5037, 1.673),  # 1
    (-19.1455, 4.3439, 1.51633),
    (1.9011, 1.4279, None),
    (-2.6129, 1.0, 1.63775),
    (6.5137, 5.0271, 1.497),  # 5
    (-5.881, 1.1811, None),
    (-45.7638, 1.3244, 1.63775),
    (9.4148, 7.121, 1.497),
    (-8.2025, 0.43, None),
    (25.5869, 1.0025, 1.755),  # 10
    (7.3237, 4.2461, 1.43875),
    (-29.7704, 0.7, None),
    (9.4127, 4.6807, 1.43875),
    (-12.185, 1.2562, 1.755),
    (10.1831, 5.2135, 1.43875),  # 15
    (-9.0854, 0.9342, None),
    (5.1719, 3.8685, 1.497),
    (14.3487, 0.4937, None),
    (1.8319, 1.69, 1.7725),
    (2.3056, 0.6, 1.51633),  # 20
    (0.0, 0.13, 1.51548),
    (0.0, 0.17, 1.521),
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
