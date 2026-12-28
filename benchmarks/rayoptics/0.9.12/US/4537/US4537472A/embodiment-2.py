"""US4537472A/embodiment-2: microscope objective, 13 elements, 1 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.8

ROWS = [  # radius (0 is flat), thickness, index
    (2.1, 1.518, 1.5927),  # 1
    (-3.782, 0.376, 1.6968),
    (1.37, 0.912, None),
    (-1.249, 1.412, 1.5213),
    (5.282, 1.606, 1.497),  # 5
    (-2.436, 0.044, None),
    (-101.671, 0.438, 1.5213),
    (3.571, 2.445, 1.43389),
    (-2.662, 0.475, 1.71852),
    (-4.798, 0.044, None),  # 10
    (4.388, 2.617, 1.43389),
    (-3.736, 0.573, 1.6445),
    (3.288, 2.416, 1.651),
    (-6.734, 0.037, None),
    (2.215, 1.15, 1.617),  # 15
    (3.358, 0.031, None),
    (1.302, 1.369, 1.883),
    (0.593, 0.248, 1.51633),
    (0.0, 0.043, 1.515),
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
