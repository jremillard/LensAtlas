"""Camera lens, 7 elements, 134.891 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (59.232, 14.0, 1.6935),  # 1
    (-559.42, 3.0, 1.64831),
    (391.8626, 10.0, None),
    (47.557, 8.0, 1.72),
    (86.869, 3.0, None),  # 5
    (606.559, 3.0, 1.75692),
    (33.3406, 10.0, None),
    (0.0, 30.0, None),
    (-33.889, 3.0, 1.68893),
    (-141.658, 5.0, None),  # 10
    (-148.666, 5.0, 1.76684),
    (-45.006, 1.0, None),
    (134.712, 4.0, 1.79668),
    (-210.1268, 6.5102, None),
    (0.0, 2.0, 1.5168),  # 15
    (0.0, 55.8969, None),  # 16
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
