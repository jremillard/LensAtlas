"""Camera lens, 11 elements, 44.957 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (72.6162, 4.586, 1.71615),  # 1
    (-138.6868, 0.15, None),
    (20.0956, 3.331, 1.48915),
    (13.9215, 5.614, None),
    (-31.0884, 2.0, 1.67158),  # 5
    (34.9125, 1.948, None),
    (-129.1819, 6.858, 1.48915),
    (44.4328, 0.15, None),
    (35.8694, 3.5, 1.85504),
    (-73.6689, 1.615, None),  # 10
    (0.0, 3.536, None),
    (-48.1616, 5.0, 1.48915),
    (-15.3531, 4.2, 1.63004),
    (-27.5447, 15.364, None),
    (-41.7757, 1.881, 1.80642),  # 15
    (43.6274, 7.121, 1.48915),
    (-34.3345, 10.621, None),
    (122.8957, 8.326, 1.49845),
    (-43.7022, 2.35, None),
    (86.4061, 4.0, 1.48915),  # 20
    (-515.6981, 1.701, None),
    (0.0, 2.0, 1.51825),
    (0.0, 2.0, None),
    (0.0, 18.0, 1.51825),
    (0.0, 4.0, None),  # 25
    (0.0, 55.0, 1.58566),
    (0.0, 1.0, None),
    (0.0, 10.0, 1.51825),
    (0.0, 1.140637, None),  # 29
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
