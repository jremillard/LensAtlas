"""Zoom lens, 6 elements, 36.01 to 68.99 mm, f/3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.33, 11.011929),
    2: (7.43, 23.788887),
    3: (4.7, 40.922198),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (6.2716, -0.00017642, 2.4266e-07, 0.0),
    3: (0.81811, 9.3811e-05, -4.8503e-07, 0.0),
    8: (0.0, 7.899e-05, 1.0881e-07, 7.2483e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-50.0, 1.5, 1.583),  # 1
        (-251.018, 1.5, None),
        (-12.236, 1.5, 1.583),
        (-11.911, 3.0, None),
        (34.631, 0.8, 1.62004),  # 5
        (15.016, 3.0, 1.48749),
        (-13.879, d7, None),
        (-43.87, 2.86, 1.583),
        (-24.496, 4.45, None),
        (-9.671, 1.2, 1.713),  # 10
        (-52.563, d11, None),  # 11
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
