"""Camera lens, 10 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.5467, 0.064, 1.5343),  # 1
    (1.3161, 0.008, None),
    (0.3852, 0.0845, 1.59424),
    (5.586, 0.032, 1.53187),
    (0.2455, 0.192, None),  # 5
    (4.1004, 0.072, 1.61636),
    (-0.2042, 0.02, 1.61637),
    (0.4122, 0.0584, 1.62508),
    (0.0, 0.0696, None),
    (-0.3732, 0.052, 1.60813),  # 10
    (-2.2112, 0.092, 1.59424),
    (-0.4107, 0.1, None),
    (1.5906, 0.108, 1.59424),
    (-0.8462, 0.4543, None),
    (-0.5685, 0.048, 1.51859),  # 15
    (-6.3761, 0.064, None),
    (0.0, 0.064, 1.51859),
    (0.0, 0.000381, None),  # 18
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
