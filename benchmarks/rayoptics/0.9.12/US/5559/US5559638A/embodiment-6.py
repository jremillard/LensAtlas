"""Camera lens, 10 elements, 28.55 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d19
    1: (2.215, 36.983588),
    2: (0.565, 42.384065),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 2.6238e-05, 2.1902e-08, -6.4562e-11, -2.9887e-13),
}  # fmt: skip


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (77.2609, 2.26, 1.804),  # 1
        (21.484, 8.058, None),
        (959.8483, 3.9, 1.84666),
        (-82.6442, d4, None),
        (55.3987, 1.9, 1.60311),  # 5
        (31.6344, 7.1133, None),
        (-38.4777, 1.8, 1.64769),
        (-220.374, 0.15, None),
        (51.4223, 6.894, 1.804),
        (-28.3015, 2.0, 1.80518),  # 10
        (-40.826, 3.9763, None),
        (22.5868, 2.8, 1.7725),
        (25.9862, 8.5681, None),
        (0.0, 4.6891, None),
        (-18.1913, 1.4902, 1.80518),  # 15
        (107.53, 3.4553, 1.6779),
        (-50.5628, 0.15, None),
        (-461.0602, 5.4843, 1.83481),
        (-21.1007, d19, None),  # 19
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
print(json.dumps(out))
