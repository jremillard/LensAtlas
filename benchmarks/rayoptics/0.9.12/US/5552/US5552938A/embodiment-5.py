"""Projection lens, 9 elements, 76.02 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (103.747, 3.0, 1.60621),  # 1
    (47.374, 7.0, None),
    (64.533, 10.0, 1.51884),
    (773.355, 10.0, None),
    (0.0, 18.0, 1.51884),  # 5
    (0.0, 18.0, 1.51884),
    (0.0, 5.0, None),
    (68.275, 8.25, 1.77735),
    (-241.619, 0.2, None),
    (84.802, 7.63, 1.77735),  # 10
    (-776.696, 4.98, None),
    (-147.871, 2.0, 1.81499),
    (44.373, 13.92, None),
    (-32.869, 2.0, 1.65364),
    (629.2, 4.98, None),  # 15
    (-70.218, 8.63, 1.77735),
    (-37.923, 0.2, None),
    (-2273.108, 4.73, 1.77735),
    (-154.565, 0.2, None),
    (83.886, 10.22, 1.77735),  # 20
    (-304.247, 4.98, None),
    (0.0, 56.0, 1.51884),
    (0.0, 2.006379, None),  # 23
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
