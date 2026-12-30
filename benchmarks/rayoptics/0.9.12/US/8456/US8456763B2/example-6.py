"""Wide-angle lens, 6 elements, 1.34 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.066  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (25.829257, 0.9, 1.729),  # 1
    (3.41547, 3.004, None),
    (39.01186, 3.015, 1.805),
    (2.721369, 0.664, None),
    (10.607716, 3.6, 1.847),  # 5
    (-13.048816, 0.5, None),
    (8.567473, 3.412, 1.697),
    (-5.567471, 0.0, None),
    (0.0, 0.745, None),
    (4.533182, 2.216, 1.729),  # 10
    (-2.033179, 0.01, None),
    (-2.033179, 0.907, 1.847),
    (28.938535, 0.5, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.5, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 0.746, None),  # 17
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
