"""Complete optics of a stiff endoscope with five relays, 1.92 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.096  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.51633),  # 1
    (0.0, 0.2, None),
    (0.0, 0.2, 1.788),
    (0.602, 0.25, None),
    (0.0, 1.2312, 1.788),  # 5
    (0.0, 2.6688, 1.788),
    (-1.999, 0.83, None),
    (7.352, 1.8, 1.6228),
    (-1.608, 0.5, 1.84666),
    (-3.771, 1.31, None),  # 10
    (-1.423, 0.51, 1.72825),
    (0.0, 2.26, 1.788),
    (-2.742, 8.47, None),
    (9.784, 12.42, 1.6398),
    (4.0, 12.33, 1.56883),  # 15
    (-10.832, 2.0, None),
    (10.832, 12.33, 1.56883),
    (-4.0, 12.42, 1.6398),
    (-9.784, 9.0, None),
    (9.784, 12.42, 1.6398),  # 20
    (4.0, 12.33, 1.56883),
    (-10.832, 2.0, None),
    (10.832, 12.33, 1.56883),
    (-4.0, 12.42, 1.6398),
    (-9.784, 9.0, None),  # 25
    (9.784, 12.42, 1.6398),
    (4.0, 12.33, 1.56883),
    (-10.832, 2.0, None),
    (10.832, 12.33, 1.56883),
    (-4.0, 12.42, 1.6398),  # 30
    (-9.784, 9.0, None),
    (9.784, 12.42, 1.6398),
    (4.0, 12.33, 1.56883),
    (-10.832, 2.0, None),
    (10.832, 12.33, 1.56883),  # 35
    (-4.0, 12.42, 1.6398),
    (-9.784, 9.0, None),
    (9.784, 12.42, 1.6398),
    (4.0, 12.33, 1.56883),
    (-10.832, 2.0, None),  # 40
    (10.832, 12.33, 1.56883),
    (-4.0, 12.42, 1.6398),
    (-9.784, 4.268751, None),  # 43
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
