"""Camera lens, 6 elements, 1.8 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.092  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.0, 1.2, 1.5168),  # 1
    (5.0, 3.52, None),
    (-573.0, 0.8, 1.5168),
    (2.79, 3.06, None),
    (23.05, 1.55, 1.8348),  # 5
    (-11.08, 1.92, None),
    (0.0, 0.13, None),
    (-11.91, 2.79, 1.755),
    (-5.3, 0.15, None),
    (5.42, 2.81, 1.713),  # 10
    (-3.5, 1.76, 1.9229),
    (-16.53, 2.22, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.25, None),  # 14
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
