"""Zoom lens, 16 elements, 14.4 to 23.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.72  # no value depends on it

POSITIONS = {  # d12, d28
    1: (31.53, 38.698053),
    2: (16.17, 44.750356),
    3: (1.2, 54.500094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-1.0802, -1.3215e-06, 7.5854e-09, -5.4625e-11, 9.5721e-14, -5.3878e-17, 0.0),
    7: (-2.0473, 2.6047e-05, -1.8488e-08, 2.0819e-10, -5.927e-13, 6.0018e-16, -7.4037e-20),
    28: (2.7752, 1.6048e-05, 4.9751e-09, 1.0564e-10, -4.4235e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (56.9121, 3.5, 1.796681),  # 1
        (32.1468, 10.798, None),
        (40.3407, 4.0, 1.6779),
        (18.9364, 11.0511, None),
        (67.5881, 2.5, 1.740999),  # 5
        (24.5702, 0.3, 1.55389),
        (27.668, 12.87, None),
        (-70.8839, 1.0, 1.49782),
        (52.2167, 3.9475, 1.625882),
        (87.3997, 0.1632, None),  # 10
        (53.5952, 6.0276, 1.834),
        (-428.5366, d12, None),
        (36.1363, 1.0, 1.834),
        (20.5624, 5.0757, 1.60562),
        (-797.7798, 5.86, None),  # 15
        (0.0, 1.5, None),
        (57.8205, 3.8995, 1.496999),
        (-70.7712, 9.074, None),
        (-33.341, 1.0, 1.803834),
        (40.3001, 0.1, None),  # 20
        (24.2732, 4.6437, 1.72825),
        (127.1802, 0.3699, None),
        (37.374, 1.3816, 1.834),
        (15.2851, 7.2505, 1.455999),
        (-53.3415, 0.1, None),  # 25
        (183.4769, 1.0, 1.834807),
        (44.9959, 6.3623, 1.58913),
        (-33.7951, d28, None),  # 28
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
