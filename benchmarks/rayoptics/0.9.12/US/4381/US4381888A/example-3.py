"""Wide-angle lens, 13 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.9994, 0.274, 1.618),  # 1
    (3.6523, 0.0057, None),
    (1.3438, 0.0742, 1.8061),
    (0.6159, 0.3006, None),
    (1.6039, 0.057, 1.804),  # 5
    (0.6185, 0.2083, None),
    (6.5542, 0.137, 1.58913),
    (-2.3202, 0.057, None),
    (5.1019, 0.057, 1.804),
    (0.7289, 0.0808, None),  # 10
    (1.1996, 0.1712, 1.80518),
    (-1.7084, 0.3835, 1.48749),
    (-0.7172, 0.0855, None),
    (-5.0194, 0.4167, 1.58913),
    (-0.659, 0.057, 1.7552),  # 15
    (24.433, 0.0399, None),
    (-3.4649, 0.1484, 1.51633),
    (-0.9369, 0.0057, None),
    (-2.4527, 0.057, 1.883),
    (1.3232, 0.4224, 1.48749),  # 20
    (-1.117, 0.0057, None),
    (-67.2607, 0.1884, 1.804),
    (-2.1609, 2.103788, None),  # 23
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
