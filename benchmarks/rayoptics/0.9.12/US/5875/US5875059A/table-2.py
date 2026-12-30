"""Zoom lens for a small image sensor, 6 elements, 5.14 to 8.46 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (6.491, 2.258, 0.8458473),
    2: (2.805, 5.944, 0.6074232),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000574, -1.3153e-05, 5.8848e-07),
    6: (0.0, -0.001694, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (38.432, 1.4, 1.62),  # 1
        (3.714, d2, None),
        (6.993, 1.635, 1.8),
        (-25.576, 2.407, None),
        (0.0, 1.111, None),  # 5
        (-103.7344, 0.9, 1.84),
        (6.287, 2.493, 1.62),
        (-6.287, d8, None),
        (0.0, 3.02, 1.54),
        (0.0, 0.729, None),  # 10
        (0.0, 0.762, 1.53),
        (0.0, d12, None),  # 12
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
print(json.dumps(out))
