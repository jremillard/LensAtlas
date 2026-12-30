"""Camera lens, 10 elements, 34.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-160.0, 1.5, 1.782),  # 1
    (35.7, 4.0, None),
    (20.0, 1.5, 1.492),
    (24.7, 4.5, None),
    (508.0, 4.0, 1.492),  # 5
    (-33.6, 0.1, None),
    (31.0, 4.0, 1.492),
    (-155.6, 26.38, None),
    (-52.76, 1.0, 1.492),
    (31.7, 2.0, None),  # 10
    (0.0, 1.0, 1.492),
    (48.0, 2.0, None),
    (0.0, 5.0, 1.569),
    (0.0, 1.8, None),
    (0.0, 2.5, None),  # 15
    (10.98, 4.3, 1.72),
    (-87.36, 0.94, None),
    (-22.2, 4.77, 1.728),
    (8.3, 1.48, None),
    (16.2, 2.9, 1.72),  # 20
    (-16.2, 12.906, None),  # 21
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
