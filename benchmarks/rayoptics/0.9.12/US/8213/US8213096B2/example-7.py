"""Camera lens, 11 elements, 50 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (43.055, 2.82, 1.74949),  # 1
    (125.846, 0.2, None),
    (18.617, 4.49, 1.43875),
    (-930.122, 0.59, None),
    (35.289, 2.33, 1.58913),  # 5
    (45.773, 2.61, None),
    (-279.675, 5.0, 1.72046),
    (10.869, 4.98, None),
    (0.0, 5.33, None),
    (-14.762, 2.0, 1.48749),  # 10
    (14.547, 8.3, 1.497),
    (-22.939, 5.17, None),
    (53.232, 2.0, 1.48749),
    (30.445, 6.29, 1.43875),
    (-35.46, 1.0, None),  # 15
    (90.0, 6.06, 1.497),
    (-44.216, 6.95, None),
    (53.978, 5.6, 1.497),
    (-16.502, 1.5, 1.603),
    (66.412, 5.0, None),  # 20
    (0.0, 1.0, 1.5168),
    (0.0, 11.79, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[19:-1])
print(json.dumps(out))
