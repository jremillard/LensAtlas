"""Zoom projection lens, 12 elements, 24.22 to 25.83 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d23
    1: (31.79, 2.04, 4.020478),
    2: (27.77, 6.06, 4.022565),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.261267, -1.08731e-07, -4.87427e-09, 3.92883e-12, -2.45537e-15),
}  # fmt: skip


def rows(d4, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (55.304, 4.5, 1.49375),  # 1
        (32.51, 9.81, None),
        (55.996, 3.25, 1.60548),
        (26.593, d4, None),
        (32.722, 2.5, 1.51825),  # 5
        (22.695, 13.56, None),
        (57.971, 12.5, 1.81078),
        (-25.981, 2.5, 1.59911),
        (-572.163, 3.01, None),
        (0.0, 18.06, None),  # 10
        (-34.963, 2.6, 1.81264),
        (88.244, 10.65, 1.62508),
        (-40.99, 0.2, None),
        (-798.156, 6.35, 1.66152),
        (-66.036, d15, None),  # 15
        (135.725, 7.2, 1.62555),
        (-104.201, 6.05, None),
        (-38.759, 3.0, 1.81264),
        (-66.512, 0.2, None),
        (74.791, 11.25, 1.60548),  # 20
        (-132.007, 20.0, None),
        (0.0, 5.6, 1.49296),
        (0.0, d23, None),  # 23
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
