"""Camera lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.1413, 0.186, 1.72),  # 1
    (5.5682, 0.006, None),
    (1.2587, 0.0698, 1.72),
    (0.5311, 0.232, None),
    (2.4881, 0.0651, 1.757),  # 5
    (0.6393, 0.0977, None),
    (4.2587, 0.3636, 1.61659),
    (-7.5941, 0.0047, None),
    (1.0986, 0.0651, 1.67),
    (0.6588, 0.4655, 1.5927),  # 10
    (-1.6073, 0.1042, None),
    (-6.3013, 0.1753, 1.757),
    (-0.8649, 0.0698, 1.80518),
    (1.84, 0.1046, None),
    (-3.0518, 0.1395, 1.6968),  # 15
    (-0.957, 0.0093, None),
    (11.4357, 0.1395, 1.6968),
    (-1.5778, 1.7557, None),  # 18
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
