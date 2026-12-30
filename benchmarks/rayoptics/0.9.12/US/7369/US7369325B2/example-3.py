"""Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d20, d22, d26
    1: (1.2377, 21.41216, 5.12179, 4.00252, 2.917036),
    2: (30.27108, 5.3944, 9.86494, 7.1866, 2.916805),
    3: (34.87241, 0.9262, 22.349, 2.51739, 2.91647),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.2017, -1.4887e-06, 6.8229e-09),
    13: (-1.4909, -3.5878e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (105.3671, 1.3, 2.00069),  # 1
        (40.5047, 4.2, 1.49782),
        (-229.3012, 0.1, None),
        (40.3105, 3.3, 1.86994),
        (302.7015, d5, None),  # 5
        (-969.6596, 1.0, 1.76684),
        (6.4483, 2.7, None),
        (-18.4419, 1.0, 1.816),
        (59.6186, 0.6191, None),
        (18.7501, 2.0, 1.84666),  # 10
        (-56.0348, d11, None),
        (0.0, 0.5, None),
        (12.3233, 2.0, 1.58313),
        (-93.1301, 0.8468, None),
        (7.0019, 2.4, 1.49782),  # 15
        (151.4598, 0.7073, None),
        (77.5884, 1.0, 1.85026),
        (6.0577, 1.0, None),
        (50.2973, 1.5, 1.49782),
        (-16.3952, d20, None),  # 20
        (13.1485, 1.7, 1.49782),
        (61.977, d22, None),
        (0.0, 1.65, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
