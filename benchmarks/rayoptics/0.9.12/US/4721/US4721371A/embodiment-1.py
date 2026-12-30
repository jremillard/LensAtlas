"""Zoom lens, 5 elements, 41.4 to 62.2 mm, f/5.6 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10
    1: (16.95, 9.97, 7.904337),
    2: (7.13, 42.26, 7.772429),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.014, 3.38e-06, 8.68e-08, -2.93e-10),
    9: (-0.955, 1.29e-05, -4.81e-08, 4.87e-11),
}  # fmt: skip


def rows(d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (18.201, 2.18, 1.8044),  # 1
        (-197.048, 1.34, None),
        (-22.066, 1.0, 1.74),
        (13.982, 5.43, None),
        (50.582, 2.2, 1.66998),  # 5
        (-14.554, d6, None),
        (-27.378, 1.0, 1.78472),
        (-142.25, d8, None),
        (75.1, 2.3, 1.49216),
        (418.467, d10, None),  # 10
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
out["f_g2"] = None  # this program cannot calculate it
out["telephoto_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
