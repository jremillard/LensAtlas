"""Camera lens, 7 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.8616, 0.074, 1.8061),  # 1
    (3.0764, 0.0023, None),
    (0.419, 0.0879, 1.8061),
    (0.6568, 0.0454, None),
    (0.7284, 0.0261, 1.78472),  # 5
    (0.2785, 0.3447, None),
    (-0.2912, 0.0265, 1.78472),
    (-0.7232, 0.0676, 1.8061),
    (-0.4339, 0.0019, None),
    (-0.7859, 0.0919, 1.713),  # 10
    (-0.4251, 0.0023, None),
    (1.8635, 0.0577, 1.713),
    (-2.2793, 0.738704, None),  # 13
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
