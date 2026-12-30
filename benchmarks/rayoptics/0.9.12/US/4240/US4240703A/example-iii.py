"""Telephoto lens with inner focusing, III, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.042  # no value depends on it

POSITIONS = {  # d8, d11, d14
    1: (0.0804, 0.1662, 0.3010629),
    2: (0.1596, 0.087, 0.2902475),
}


def rows(d8, d11, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.4293, 0.0253, 1.48749),  # 1
        (1.8527, 0.0015, None),
        (0.287, 0.0507, 1.48749),
        (-1.0759, 0.0166, None),
        (-0.9899, 0.0152, 1.7552),  # 5
        (1.3118, 0.0917, None),
        (0.1395, 0.0096, 1.58913),
        (0.1232, d8, None),
        (0.3984, 0.0101, 1.7552),
        (1.7566, 0.0076, 1.66755),  # 10
        (0.1965, d11, None),
        (0.2569, 0.0152, 1.69895),
        (2.0522, 0.0076, 1.72342),
        (0.2728, d14, None),  # 14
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
