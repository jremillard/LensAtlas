"""Camera lens, 11 elements, 45.003 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d18, d24
    1: (15.285, 2.006026),
    2: (16.729, 2.006177),
    3: (20.204, 2.005979),
}


def rows(d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (45.691, 6.3, 1.71615),  # 1
        (-227.338, 0.45, None),
        (19.461, 3.95, 1.48915),
        (14.454, 5.28, None),
        (-41.998, 2.6, 1.67158),  # 5
        (23.287, 5.26, None),
        (-105.001, 6.83, 1.48915),
        (30.998, 3.8, 1.85504),
        (-278.888, 3.54, None),
        (0.0, 5.05, None),  # 10
        (-170.607, 5.75, 1.48915),
        (-20.391, 2.45, 1.63004),
        (-32.789, 8.416, None),
        (-48.133, 2.7, 1.80642),
        (45.114, 6.69, 1.48915),  # 15
        (-39.276, 7.688, None),
        (124.02, 7.67, 1.49845),
        (-41.313, d18, None),
        (59.593, 6.42, 1.48915),
        (-1030.16, 2.0, None),  # 20
        (0.0, 18.5, 1.51825),
        (0.0, 1.0, None),
        (0.0, 50.5, 1.69979),
        (0.0, d24, None),  # 24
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
print(json.dumps(out))
