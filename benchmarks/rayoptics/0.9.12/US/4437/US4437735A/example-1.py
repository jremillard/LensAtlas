"""Wide-angle lens, 13 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (238.52, 24.42, 1.58913),  # 1
    (566.77, 0.73, None),
    (150.61, 7.81, 1.7859),
    (68.82, 27.35, None),
    (174.88, 5.86, 1.8061),  # 5
    (70.34, 16.6, None),
    (177.05, 16.11, 1.80518),
    (-1764.08, 6.35, None),
    (240.22, 4.88, 1.713),
    (79.25, 20.36, None),  # 10
    (178.37, 17.09, 1.7552),
    (-303.55, 36.53, 1.51633),
    (-86.89, 8.3, None),
    (1014.0, 41.02, 1.7725),
    (-69.82, 4.88, 1.7552),  # 15
    (230.52, 10.65, None),
    (-134.41, 4.88, 1.883),
    (159.19, 29.54, 1.48749),
    (-107.77, 0.73, None),
    (3555.27, 21.49, 1.6968),  # 20
    (-171.52, 0.73, None),
    (-5794.06, 20.02, 1.7725),
    (-221.47, 178.127469, None),  # 23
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
