"""Zoom lens, 13 elements, 48.3 to 72.5 mm, f/2.5 to 2.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d25
    1: (3.0, 20.859, 6.619445),
    2: (19.168, 10.634, 6.619589),
    3: (38.462, 2.5, 6.619307),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -5.7067e-07, -1.3108e-10, 2.6152e-13),
}  # fmt: skip


def rows(d6, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (394.515, 3.0, 1.62041),  # 1
        (42.736, 12.0, None),
        (1340.77, 2.5, 1.62041),
        (148.339, 0.1, None),
        (88.727, 6.5, 1.5834),  # 5
        (2897.123, d6, None),
        (79.565, 5.0, 1.618),
        (987.596, 3.0, None),
        (68.314, 3.0, 1.84666),
        (38.82, 2.0, None),  # 10
        (44.052, 6.0, 1.618),
        (-130.793, d12, None),
        (40.53, 8.0, 1.80518),
        (153.636, 3.0, 1.65446),
        (30.126, 12.0, None),  # 15
        (-120.615, 4.0, 1.84666),
        (63.866, 14.0, None),
        (-175.064, 5.6, 1.62041),
        (-56.865, 0.1, None),
        (119.748, 8.2, 1.5168),  # 20
        (-158.512, 0.1, None),
        (63.645, 9.0, 1.5168),
        (793.405, 5.0, None),
        (0.0, 40.0, 1.5168),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
