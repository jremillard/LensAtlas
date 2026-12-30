"""Reproduction lens, 4 elements, 184.5 mm, f/9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (12.505, 142.7439),
    2: (6.545, 175.7078),
    3: (12.505, 142.7439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.2489e-06, 1.5782e-08, -3.0967e-11, -3.2367e-15),
    2: (0.0, 3.6399e-06, 9.1574e-09, 6.1421e-12, -5.6769e-14),
    6: (0.0, -4.7504e-07, -1.2528e-09, 1.1014e-11, -5.4139e-14),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-39.78, 5.1, 1.8467),  # 1
        (-68.84, 8.1, None),
        (123.49, 10.3, 1.671),
        (-53.99, 4.9, None),
        (0.0, d5, None),  # 5
        (-169.51, 7.2, 1.744),
        (-43.39, 4.6, None),
        (-39.84, 3.5, 1.7856),
        (263.81, d9, None),  # 9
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
