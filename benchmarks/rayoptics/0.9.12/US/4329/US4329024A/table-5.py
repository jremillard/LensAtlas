"""Night vision lens, 10 elements, 161 mm, f/1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (272.825, 10.16, 1.55671),  # 1
    (1455.915, 0.5, None),
    (204.745, 26.47, 1.53375),
    (-333.775, 5.72, 1.69895),
    (460.306, 0.5, None),  # 5
    (160.213, 22.61, 1.59181),
    (-759.08, 5.72, 1.52944),
    (172.784, 144.02, None),
    (52.744, 9.91, 1.55671),
    (-168.109, 3.56, 1.69895),  # 10
    (-474.36, 1.22, None),
    (0.0, 1.84, None),
    (0.0, 3.0, 1.54739),
    (0.0, 39.916, 1.69895),
    (0.0, 2.03, None),  # 15
    (-117.528, 3.05, 1.80518),
    (117.528, 5.987, None),  # 17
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
