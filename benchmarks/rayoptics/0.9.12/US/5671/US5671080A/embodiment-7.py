"""Camera lens, 6 elements, 24 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.3, None),  # 1
    (12.2339, 2.5, 1.804),
    (-12.2339, 0.01, None),
    (-12.0048, 0.8, 1.53256),
    (12.0048, 3.6474, None),  # 5
    (-5.938, 0.8, 1.801),
    (29.7515, 0.4688, None),
    (20.3173, 4.5, 1.60311),
    (-7.7736, 0.15, None),
    (83.4852, 2.9, 1.67003),  # 10
    (-11.0129, 0.46, None),
    (-8.5224, 0.9, 1.883),
    (-16.2604, 2.0, None),
    (0.0, 4.63, 1.54771),
    (0.0, 2.1, 1.5242),  # 15
    (0.0, 8.0, 1.51633),
    (0.0, 5.0, None),
    (0.0, 0.75, 1.48749),
    (0.0, 1.400135, None),  # 19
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
