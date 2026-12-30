"""Zoom lens, 10 elements, 29 to 102.5 mm, f/3.5 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d19
    1: (48.115, 1.731, 9.976129),
    2: (18.076, 13.503, 12.0132),
    3: (1.066, 36.735, 18.06712),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -7.6581e-06, -2.8641e-08, -5.1017e-11),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (148.623, 1.804, 1.834),  # 1
        (31.2862, 6.0002, None),
        (92.9381, 1.6164, 1.834),
        (43.1627, 3.0005, None),
        (37.7577, 5.3597, 1.84666),  # 5
        (102.2288, d6, None),
        (19.9071, 5.5011, 1.56883),
        (-65.0904, 1.8, 1.84666),
        (-110.204, 1.0, None),
        (0.0, 1.0, None),  # 10
        (20.9198, 5.5979, 1.49782),
        (-23.02, 1.5, 1.834),
        (31.7353, 7.0874, None),
        (-611.9823, 3.0862, 1.5927),
        (-26.8949, 9.3831, None),  # 15
        (-11.785, 1.0, 1.7859),
        (-37.0224, d17, None),
        (-1221.4696, 6.0, 1.63636),
        (-56.4546, d19, None),  # 19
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
