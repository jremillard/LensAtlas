"""Camera lens, 10 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.5771, 0.0624, 1.53187),  # 1
    (1.1395, 0.0096, None),
    (0.3863, 0.0889, 1.59424),
    (4.0873, 0.0298, 1.53187),
    (0.2594, 0.182, None),  # 5
    (1.8215, 0.072, 1.56606),
    (-0.1794, 0.024, 1.56028),
    (0.3579, 0.0626, 1.56606),
    (-38.0006, 0.064, None),
    (-0.3624, 0.04, 1.65968),  # 10
    (-5.2876, 0.104, 1.59424),
    (-0.4172, 0.096, None),
    (1.6014, 0.112, 1.59424),
    (-0.8313, 0.4871, None),
    (-0.5332, 0.0464, 1.51859),  # 15
    (-5.7546, 0.032, None),
    (0.0, 0.08, 1.51859),
    (0.0, 0.000298, None),  # 18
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
