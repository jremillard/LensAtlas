"""Zoom lens, 10 elements, 142.8 to 196 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d21
    1: (41.82, 3.0, 162.447826),
    2: (19.37, 11.01, 162.441213),
    3: (0.21, 20.38, 162.467817),
}


def rows(d8, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (323.173, 6.01, 1.80501),  # 1
        (3558.927, 0.02, None),
        (291.404, 3.0, 1.805),
        (76.39, 7.93, None),
        (250.961, 1.8, 1.805),  # 5
        (74.763, 10.18, None),
        (79.397, 10.68, 1.59485),
        (413.72, d8, None),
        (118.08, 6.04, 1.76285),
        (299.574, 0.02, None),  # 10
        (48.522, 9.4, 1.72296),
        (94.221, 9.47, None),
        (136.25, 1.8, 1.80501),
        (39.134, 2.57, None),
        (56.702, 12.0, 1.79138),  # 15
        (-1110.558, d16, None),
        (0.0, 3.0, None),
        (-151.91, 1.8, 1.80503),
        (97.083, 15.0, None),
        (392.141, 7.02, 1.72188),  # 20
        (-96.955, d21, None),  # 21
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
