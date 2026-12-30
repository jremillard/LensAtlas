"""CCD camera lens, 5.52 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.28  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (11.41, 1.3, 1.48749),  # 1
    (4.635, 1.26, None),
    (27.311, 0.8, 1.5168),
    (5.257, 3.25, None),
    (12.625, 2.19, 1.834),  # 5
    (-16.994, 2.01, None),
    (0.0, 1.91, None),
    (-16.722, 0.7, 1.84666),
    (10.376, 0.24, None),
    (32.133, 1.94, 1.62041),  # 10
    (-6.825, 0.1, None),
    (9.282, 2.3, 1.58913),
    (-15.452, 0.0, None),
    (0.0, 3.46, 1.5168),
    (0.0, 5.7602, None),  # 15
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
