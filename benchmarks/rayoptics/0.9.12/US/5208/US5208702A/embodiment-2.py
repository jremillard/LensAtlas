"""Endoscope objective, 5 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, -0.0012677, 0.013626, -0.0010468, 8.2808e-07),
    8: (0.0, -0.28698, 0.022277, 0.0020339, -0.00030968),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (90.9302, 0.4011, 1.51633),  # 1
    (0.8938, 1.1054, None),
    (-9.7941, 1.2474, 1.84666),
    (-2.2534, 0.0747, None),
    (0.0, 1.6148, None),  # 5
    (3.8553, 0.2169, 1.84666),
    (2.1578, 1.2396, 1.56873),
    (-42.2973, 0.2023, None),
    (5.2064, 0.7308, 1.51633),
    (0.0, 1.3369, 1.54814),  # 10
    (0.0, 0.3565, 1.52287),
    (0.0, -0.04512978, None),  # 12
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
