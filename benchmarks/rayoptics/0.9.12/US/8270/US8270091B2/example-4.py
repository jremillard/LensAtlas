"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d8, d18
    1: (1.558, 0.162, -0.0004165697),
    2: (0.987, 0.424, -0.0002186057),
    3: (1.534, 0.162, -0.0004058381),
    4: (0.963, 0.424, -0.0002031765),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 0.0069545, 0.059511, -0.72774, 1.5035, -1.0715, -0.98021, 1.9309, -0.88208),
}  # fmt: skip


def rows(d3, d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (6.945, 0.087, 1.6667),  # 1
        (1.205, 0.008, 1.5277),
        (1.089, d3, None),
        (2.754, 0.274, 1.8348),
        (-8.88, 1.112, None),  # 5
        (0.0, 0.837, None),
        (4.477, 0.122, 1.755),
        (-2.657, d8, None),
        (-0.895, 0.054, 1.8052),
        (2.977, 0.106, None),  # 10
        (-1.245, 0.323, 1.755),
        (-1.101, 0.011, None),
        (5.764, 0.386, 1.497),
        (-1.151, 0.011, None),
        (2.076, 0.198, 1.7292),  # 15
        (21.412, 0.678, None),
        (0.0, 1.205, 1.5163),
        (0.0, d18, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
