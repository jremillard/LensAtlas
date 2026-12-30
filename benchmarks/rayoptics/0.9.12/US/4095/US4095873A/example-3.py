"""Camera lens, 11 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (349.515, 33.883, 1.618),  # 1
    (1026.524, 0.485, None),
    (134.82, 5.825, 1.618),
    (76.01, 36.65, None),
    (122.5, 5.825, 1.618),  # 5
    (77.874, 15.631, None),
    (160.796, 5.874, 1.618),
    (79.277, 19.417, None),
    (0.0, 7.282, 1.51633),
    (0.0, 2.427, None),  # 10
    (358.447, 10.874, 1.6968),
    (277.141, 78.35, 1.80518),
    (-611.117, 13.592, None),
    (614.078, 56.699, 1.72),
    (-152.981, 0.388, None),  # 15
    (-465.534, 5.825, 1.84666),
    (198.544, 15.243, None),
    (0.0, 5.825, 1.84666),
    (386.976, 31.893, 1.618),
    (-162.636, 0.485, None),  # 20
    (291.641, 29.612, 1.757),
    (-449.447, 181.155, None),  # 22
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_a"] = focal_length(build(ROWS[0:8]))
print(json.dumps(out))
