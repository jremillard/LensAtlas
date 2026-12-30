"""Camera lens, 11 elements, 50.709 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.45, 7.15, 1.83481),  # 1
    (26.92, 2.96, None),
    (44.48, 4.48, 1.84666),
    (22.41, 7.08, None),
    (124.3, 9.52, 1.6393),  # 5
    (-35.87, 9.99, 1.48749),
    (39.13, 10.0, 1.65844),
    (-11600.0, 3.71, None),
    (-61.82, 4.01, 1.62041),
    (-28.89, 13.9, None),  # 10
    (0.0, 8.14, None),
    (26.81, 4.99, 1.84666),
    (30.42, 6.16, None),
    (-277.9, 1.29, 1.6398),
    (22.35, 14.0, 1.497),  # 15
    (-16.64, 1.59, 1.6393),
    (-39.88, 0.2, None),
    (-87.65, 2.32, 1.83481),
    (-60.61, 61.19771, None),  # 19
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
