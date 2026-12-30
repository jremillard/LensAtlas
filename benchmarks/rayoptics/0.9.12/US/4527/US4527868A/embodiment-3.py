"""Telephoto lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (68.0208, 8.0005, 1.497),  # 1
    (-266.8289, 0.2021, None),
    (42.3597, 6.4007, 1.497),
    (145.2983, 2.2019, None),
    (281.4384, 3.2018, 1.63636),  # 5
    (46.8152, 14.0014, None),
    (26.0506, 4.8014, 1.72),
    (42.5384, 2.8022, None),
    (21.7106, 2.0, 1.51454),
    (14.8613, 6.4, None),  # 10
    (-76.2281, 1.6014, 1.6134),
    (23.0764, 3.2, 1.618),
    (41.1764, 12.4018, None),
    (69.72, 1.6006, 1.70154),
    (40.7171, 3.2, 1.697),  # 15
    (-70.5357, 35.799948, None),  # 16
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
