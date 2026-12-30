"""Zoom lens, 10 elements, 36 to 102 mm, f/2.55 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (21.94, 7.104355),
    2: (8.677, 16.95417),
    3: (0.8, 33.52509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.852202, -1.07034e-05, -5.05001e-08, -9.70392e-11, 6.86186e-14),
    17: (-0.312935, 6.67373e-07, 6.5676e-08, -6.45361e-10, 1.9994e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-60.769, 1.0, 1.835),  # 1
        (34.347, 0.903, None),
        (36.154, 4.212, 1.84666),
        (196.627, d4, None),
        (21.286, 8.775, 1.59551),  # 5
        (-43.099, 0.8, 1.788),
        (-121.542, 0.1, None),
        (24.645, 3.429, 1.56732),
        (-457.413, 0.68, None),
        (-84.079, 1.0, 1.84666),  # 10
        (18.556, 8.919, 1.497),
        (-36.681, 1.0, None),
        (0.0, 11.791, None),
        (-90.418, 5.902, 1.84666),
        (-12.365, 1.0, 1.883),  # 15
        (-94.1, 5.297, None),
        (-12.796, 1.0, 1.755),
        (-32.878, d18, None),  # 18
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
