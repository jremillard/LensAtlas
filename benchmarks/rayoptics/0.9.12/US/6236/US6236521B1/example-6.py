"""Digital still camera lens, 5 elements, 0.9404 to 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.047  # no value depends on it

POSITIONS = {  # d2, d12
    1: (1.3, 0.4931982),
    2: (1.53, 0.492469),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0329786, -0.0981517, 0.0458637, 0.0),
    9: (0.0, -0.0758203, -0.0194961, 0.0380518, -0.0274684),
}  # fmt: skip


def rows(d2, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (3.492, 0.15, 1.772499),  # 1
        (1.069, d2, None),
        (1.027, 0.43, 1.743997),
        (24.503, 0.09, None),
        (0.0, 0.54, None),  # 5
        (-0.582, 0.11, 1.84666),
        (2.694, 0.54, 1.6779),
        (-0.85, 0.04, None),
        (1.494, 0.39, 1.772499),
        (-8.547, 0.22, None),  # 10
        (0.0, 0.74, 1.51633),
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
