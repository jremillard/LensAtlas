"""Zoom lens, 10 elements, 8.11 to 45 mm, f/2.88 to 3.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (1.0, 19.0, 8.721, 16.712, -6.7524e-05),
    2: (11.455, 8.545, 4.972, 20.461, 0.0004239832),
    3: (18.313, 1.687, 4.837, 20.596, -8.51088e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.0735358344, -3.802321152e-05, -5.752001227e-07, 3.949579841e-08, -1.128302302e-09),
    18: (-0.2657297249, 4.041192633e-05, -1.44702666e-06, 1.485066987e-08, -9.926608602e-10),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (52.0657, 1.49999, 1.84666),  # 1
        (30.5464, 6.74895, 1.497),
        (-211.7404, 0.1, None),
        (26.7405, 4.37914, 1.713),
        (95.7874, d5, None),  # 5
        (-9103.4885, 1.0, 1.883),
        (8.4282, 3.44255, None),
        (-21.6421, 1.46263, 1.52249),
        (10.0336, 3.10282, 1.84666),
        (46.1903, d10, None),  # 10
        (0.0, 1.5, None),
        (16.4229, 2.08166, 1.5176),
        (-400.1927, d13, None),
        (13.1863, 1.8, 1.84666),
        (7.3701, 3.20712, 1.48749),  # 15
        (-21.152, 1.20435, None),
        (-6.5727, 1.84345, 1.5176),
        (-6.4671, d18, None),
        (0.0, 1.2, 1.5168),
        (0.0, d20, None),  # 20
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
