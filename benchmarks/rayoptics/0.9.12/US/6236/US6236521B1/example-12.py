"""Digital still camera lens, 5 elements, 0.94815 to 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.047  # no value depends on it

POSITIONS = {  # d2, d13
    1: (1.1, 0.4319233),
    2: (1.27, 0.4326268),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.157488, 0.0403051, -0.137226),
}  # fmt: skip


def rows(d2, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (6.75, 0.14, 1.696797),  # 1
        (1.003, d2, None),
        (1.197, 0.4, 1.772499),
        (-3.396, 0.2, None),
        (0.0, 0.46, None),  # 5
        (-0.539, 0.1, 1.84666),
        (-30.127, 0.06, None),
        (65.281, 0.5, 1.696797),
        (-0.834, 0.04, None),
        (1.723, 0.36, 1.583126),  # 10
        (-3.113, 0.2, None),
        (0.0, 0.68, 1.51633),
        (0.0, d13, None),  # 13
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
print(json.dumps(out))
