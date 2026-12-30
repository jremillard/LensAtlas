"""Camera lens, 10 elements, 152.4 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (125.086, 10.616, 1.74931),  # 1
    (442.245, 0.25, None),
    (65.984, 9.81, 1.67252),
    (36.141, 12.205, 1.745),
    (104.861, 1.815, None),  # 5
    (221.868, 2.8, 1.69875),
    (46.207, 20.927, None),
    (-78.372, 2.77, 1.74931),
    (-93.697, 0.25, None),
    (94.767, 7.75, 1.745),  # 10
    (-104.131, 2.53, 1.65429),
    (87.238, 1.957, None),
    (280.987, 19.368, 1.80785),
    (-91.07, 10.914, 1.70166),
    (-71.562, 11.206, 1.71686),  # 15
    (-184.989, 84.74, None),  # 16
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
