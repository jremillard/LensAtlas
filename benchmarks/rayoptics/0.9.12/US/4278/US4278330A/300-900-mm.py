"""Mirror telephoto zoom lens, 300 to 900 mm, 7 lenses behind one mirror. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d14
    1: (-7.534, -57.62, -7.468, -69.982),
    2: (-20.531, -44.623, -13.033, -64.395),
    3: (-29.824, -35.33, -18.022, -59.34),
    4: (-36.664, -28.49, -22.561, -54.728),
    5: (-41.82, -23.334, -26.736, -50.488),
    6: (-45.783, -19.37, -30.608, -46.558),
    7: (-48.882, -16.272, -34.226, -42.888),
    8: (-51.338, -13.815, -37.627, -39.442),
    9: (-53.31, -11.844, -40.842, -36.183),
    10: (-54.908, -10.246, -43.894, -33.09),
    11: (-56.215, -8.939, -46.803, -30.14),
    12: (-57.291, -7.863, -49.586, -27.317),
    13: (-58.154, -7.0, -52.492, -24.655),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
}  # fmt: skip


def rows(d2, d4, d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-1041.4, -335.0, "mirror"),  # 1
        (0.0, d2, None),
        (1122.04, -5.08, 1.6203),
        (-111.11, d4, None),
        (198.69, -7.62, 1.755),  # 5
        (82.29, -5.08, 1.6203),
        (166.79, -203.2, None),
        (-416.23, -5.08, 1.755),
        (-93.46, d9, None),
        (-380.0, -10.16, 1.6203),  # 10
        (146.62, -0.508, None),
        (-60.17, -17.78, 1.6203),
        (82.29, -5.08, 1.755),
        (380.0, d14, None),  # 14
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
table = rows(*POSITIONS[9])
lens = build(table)
out["f_9"] = focal_length(lens)
table = rows(*POSITIONS[10])
lens = build(table)
out["f_10"] = focal_length(lens)
table = rows(*POSITIONS[11])
lens = build(table)
out["f_11"] = focal_length(lens)
table = rows(*POSITIONS[12])
lens = build(table)
out["f_12"] = focal_length(lens)
table = rows(*POSITIONS[13])
lens = build(table)
out["f_13"] = focal_length(lens)
print(json.dumps(out))
