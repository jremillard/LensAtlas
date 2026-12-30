"""Endoscope objective, 5 elements, f/4.338. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.076  # no value depends on it
DISTANCE = 33.1  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0987, 1.51742),  # 1
    (0.8534, 0.2287, None),
    (5.698, 1.3539, 1.883),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.52134),  # 5
    (0.0, 0.04, None),
    (0.0, 1.4573, 1.883),
    (-2.0252, 0.5148, None),
    (5.6154, 0.8, 1.72916),
    (-1.8041, 0.8169, 1.92286),  # 10
    (-5.7801, 1.0995, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.02, 1.51),
    (0.0, 0.7, 1.61062),
    (0.0, 0.0261, None),  # 15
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
