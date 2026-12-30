"""Camera lens, 8 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d16
    1: (0.155, 1.596899),
    2: (0.135, 1.697976),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (2.752, 0.167, 1.697),  # 1
        (10.49, 0.008, None),
        (1.421, 0.082, 1.697),
        (0.53, 0.387, None),
        (1.34, 0.061, 1.603),  # 5
        (0.58, 0.176, None),
        (1.032, 0.245, 1.717),
        (-9.947, d8, None),
        (0.0, 0.221, 1.603),
        (-0.799, 0.101, None),  # 10
        (-0.78, 0.074, 1.805),
        (2.379, 0.069, None),
        (-2.431, 0.169, 1.64),
        (-0.741, 0.008, None),
        (4.377, 0.161, 1.64),  # 15
        (-1.385, d16, None),  # 16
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
