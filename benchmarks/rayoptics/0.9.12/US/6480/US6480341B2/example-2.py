"""Zoom lens, 8 elements, 25.2 to 66.5 mm, f/4.1 to 7.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12, d16
    1: (2.7071, 2.8164, 9.1567, 7.397072),
    2: (5.9253, 1.7739, 5.6792, 17.841575),
    3: (9.2335, 1.1459, 4.0139, 26.551913),
    4: (14.6653, 0.5125, 2.7371, 36.687514),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.655e-05, 1.8608e-06, -8.357e-08, 1.2265e-09),
    12: (4.2908, 0.00019201, 1.8515e-06, -1.1336e-08, 3.3262e-10),
    13: (-1.2248, 0.00012619, 1.4326e-06, -1.9855e-08, -3.3942e-11),
    14: (0.0, 5.1695e-05, 1.6501e-06, -3.3607e-10, -1.9424e-10),
}  # fmt: skip


def rows(d4, d8, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-134.8633, 0.9, 1.84666),  # 1
        (217.7687, 0.1, None),
        (30.9343, 2.1, 1.51823),
        (-286.2467, d4, None),
        (-21.1047, 0.8, 1.7433),  # 5
        (16.5428, 0.3, None),
        (12.5094, 1.5, 1.76182),
        (21.4485, d8, None),
        (0.0, 0.85, None),
        (13.692, 1.5, 1.92286),  # 10
        (9.0803, 4.2, 1.7433),
        (-19.8642, d12, None),
        (-47.3887, 3.5, 1.68893),
        (-22.3994, 3.65, None),
        (-9.9448, 1.0, 1.8042),  # 15
        (-60.3571, d16, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
