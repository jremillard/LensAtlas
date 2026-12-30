"""Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (4.78, 0.32, 0.63, 0.525945),
    2: (2.35, 0.38, 3.0, 0.453381),
    3: (0.21, 0.78, 4.73, 0.436591),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000463841, 0.00108537, -6.9834e-05),
    2: (0.0, -0.00188067, 0.00155321, 0.000117595),
    4: (-0.937, 0.00197158, -0.00162289, 0.0),
    5: (0.0, 0.0338035, -0.0114048, 0.00203601),
    7: (-0.819, -0.00316022, 0.0255549, -0.0044906),
    9: (-15.541, -0.00665987, 0.000178885, -4.33306e-06),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-6.732, 0.5, 1.52542),  # 1
        (6.165, d2, None),
        (0.0, -0.01, None),
        (2.048, 1.35, 1.52542),
        (-3.022, d5, None),  # 5
        (183.412, 0.5, 1.60687),
        (1.933, d7, None),
        (-17.147, 0.78, 1.8061),
        (-6.33, 2.73, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
