"""Telephoto lens with inner focusing, I, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.042  # no value depends on it

POSITIONS = {  # d8, d11, d13
    1: (0.132, 0.1551, 0.3057798),
    2: (0.2254, 0.0617, 0.2948597),
}


def rows(d8, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.3488, 0.0482, 1.48749),  # 1
        (-0.4895, 0.0199, None),
        (-0.4278, 0.0126, 1.72342),
        (1.7887, 0.0029, None),
        (0.2946, 0.033, 1.48749),  # 5
        (33.865, 0.0617, None),
        (0.1607, 0.0185, 1.58913),
        (0.1294, d8, None),
        (0.3936, 0.0101, 1.7552),
        (-130.8662, 0.0076, 1.66755),  # 10
        (0.1989, d11, None),
        (0.2116, 0.0126, 1.7552),
        (0.2193, d13, None),  # 13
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
