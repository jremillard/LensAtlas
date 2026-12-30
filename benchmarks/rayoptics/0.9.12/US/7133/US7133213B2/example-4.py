"""Zoom lens, 16 elements, 18.5 to 67.9 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29
    1: (2.0, 12.79, 1.0, 12.12, 38.521721),
    2: (13.27, 6.6, 7.43, 5.69, 44.955381),
    3: (27.99, 2.75, 11.52, 1.6, 49.040478),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.8114, 1.2672e-05, -3.8269e-08, 9.8377e-11, -7.3351e-14),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (151.2364, 1.8, 1.84666),  # 1
        (62.8398, 6.4, 1.713),
        (-1406.5626, 0.1, None),
        (39.3712, 5.0, 1.713),
        (79.72, d5, None),  # 5
        (60.3132, 0.05, 1.55389),
        (52.8688, 1.2, 1.83481),
        (10.8038, 5.35, None),
        (-33.5317, 0.8, 1.83481),
        (31.7747, 0.1, None),  # 10
        (22.1158, 6.65, 1.84666),
        (-24.7341, 0.65, None),
        (-18.7145, 0.9, 1.83481),
        (-96.7465, d14, None),
        (77.5773, 1.0, 1.84666),  # 15
        (22.8979, 3.1, 1.49782),
        (-29.3394, 0.1, None),
        (21.6214, 3.0, 1.48749),
        (-65.7425, d19, None),
        (-66.6153, 2.6, 1.84666),  # 20
        (-18.7149, 0.25, None),
        (-17.0173, 1.0, 1.83481),
        (78.1841, d23, None),
        (-238.6949, 4.0, 1.60311),
        (-20.3768, 0.1, None),  # 25
        (61.8499, 3.95, 1.60311),
        (-36.7762, 1.05, None),
        (-23.617, 1.1, 1.80518),
        (-88.5913, d29, None),  # 29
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
