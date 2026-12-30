"""Zoom lens, embodiment 14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (17.679, 10.0541),
    2: (13.934, 19.94799),
    3: (11.0, 32.54431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.0005581, 2.7158e-06, -8.3236e-08, 8.8213e-11, 5.208e-11, -1.5429e-12),
    2: (0.0, -0.00042544, 3.5182e-06, 3.8382e-08, -4.8088e-10, -1.0504e-10, 0.0),
    6: (0.0, 0.00032218, -1.1562e-05, 4.9764e-07, -1.1956e-08, 1.4016e-10, -6.1299e-13),
    7: (0.0, 0.00013693, -1.3115e-06, -1.9093e-09, 9.9314e-11, -3.5176e-13, -2.9031e-16),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (28.026, 1.9, 1.62017),  # 1
        (14.868, 3.6, None),
        (74.988, 3.5, 1.48749),
        (-10.07, 1.533, None),
        (0.0, d5, None),  # 5
        (-10.637, 1.2, 1.493),
        (-80.645, d7, None),  # 7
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
