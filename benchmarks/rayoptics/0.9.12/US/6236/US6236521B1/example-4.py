"""Digital still camera lens, 5 elements, 0.97147 to 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.049  # no value depends on it

POSITIONS = {  # d2, d12
    1: (1.3, 0.2247235),
    2: (1.41, 0.226565),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.0374809, -0.299963, 0.0),
    10: (0.0, 0.140788, -0.0366529, 0.0189036),
}  # fmt: skip


def rows(d2, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (5.506, 0.18, 1.772499),  # 1
        (0.975, d2, None),
        (1.059, 0.45, 1.6779),
        (-2.511, 0.2, None),
        (0.0, 0.55, None),  # 5
        (-0.574, 0.18, 1.84666),
        (6.627, 0.65, 1.696797),
        (-1.025, 0.05, None),
        (1.928, 0.5, 1.6779),
        (-2.424, 0.13, None),  # 10
        (0.0, 0.85, 1.51633),
        (0.0, d12, None),  # 12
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
