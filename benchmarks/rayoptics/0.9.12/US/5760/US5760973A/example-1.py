"""Camera lens, 7 elements, 28.1 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12
    1: (17.21803,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0665, -2.72e-05, -1.415e-06, 4.466e-08, -6.139e-10),
    11: (0.5327, -8.3178e-05, 2.884e-06, -1.0011e-07, 1.0731e-09),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-24.427, 1.0, 1.64769),  # 1
        (48.935, 0.08, None),
        (12.031, 3.43, 1.757),
        (-14.84, 0.9, 1.68893),
        (-36.502, 0.8, None),  # 5
        (0.0, 2.41, None),
        (-10.144, 0.8, 1.48749),
        (34.733, 4.37, 1.835),
        (-8.514, 0.8, 1.74077),
        (-19.156, 2.45, None),  # 10
        (-9.27, 1.2, 1.60342),
        (-16.394, d12, None),  # 12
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
