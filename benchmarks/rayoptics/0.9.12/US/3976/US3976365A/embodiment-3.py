"""Camera lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.1566, 0.1859, 1.72),  # 1
    (5.5649, 0.006, None),
    (1.1925, 0.0697, 1.72),
    (0.5291, 0.231, None),
    (2.6413, 0.0651, 1.757),  # 5
    (0.6309, 0.0976, None),
    (3.945, 0.3837, 1.61659),
    (-11.256, 0.0046, None),
    (1.0887, 0.0651, 1.67),
    (0.6404, 0.4359, 1.5934),  # 10
    (-1.7832, 0.1041, None),
    (-12.1151, 0.2012, 1.757),
    (-0.8601, 0.0697, 1.80518),
    (1.844, 0.1104, None),
    (-3.1194, 0.1301, 1.6968),  # 15
    (-0.9239, 0.0093, None),
    (8.9834, 0.1394, 1.6968),
    (-1.7999, 1.7557, None),  # 18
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
