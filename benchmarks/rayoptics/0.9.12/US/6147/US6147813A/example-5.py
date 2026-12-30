"""Zoom lens, 3 elements, 28 to 52.64 mm, f/6.73 to 12.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (20.6029, 5.756153),
    2: (15.4922, 17.4529),
    3: (12.2319, 31.4811),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.492914, -0.000967302, 2.08814e-05, -9.42597e-07, 3.63997e-08),
    2: (-14.1429, -0.000416743, 3.56787e-05, -2.0533e-06, 1.28731e-07),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (-50.2903, 1.1, 1.747898),  # 1
        (24.7752, 2.13999, None),
        (37.8499, 3.0, 1.488893),
        (-7.44993, d4, None),
        (-13.8326, 1.0, 1.588121),  # 5
        (495.329, d6, None),  # 6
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
