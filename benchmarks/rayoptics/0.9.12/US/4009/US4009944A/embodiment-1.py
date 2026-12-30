"""Camera lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (269.94, 16.33, 1.8061),  # 1
    (787.86, 0.41, None),
    (103.54, 6.12, 1.734),
    (46.49, 27.11, None),
    (147.79, 4.98, 1.7859),  # 5
    (48.09, 15.68, 1.71736),
    (123.7, 0.98, None),
    (80.02, 4.82, 1.7859),
    (55.52, 17.72, None),
    (133.6, 49.48, 1.757),  # 10
    (-53.07, 6.12, 1.54072),
    (-176.35, 7.47, None),
    (-144.49, 7.35, 1.80518),
    (178.09, 8.61, None),
    (-457.68, 14.92, 1.618),  # 15
    (-82.64, 0.73, None),
    (571.54, 19.03, 1.56873),
    (-123.54, 161.726631, None),  # 18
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
out["bf"] = focus(lens)
print(json.dumps(out))
