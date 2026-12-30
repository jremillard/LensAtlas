"""Infrared projection lens, 3 elements, 4.48 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.5338, -0.016683, 0.65136, -0.8196, -5.5711, 27.162, -43.388, 25.09),
    4: (-127.56, 0.95327, -1.9955, -5.4293, 39.36, 65.879, -635.99, 941.13),
    5: (-400.49, -2.455, 10.158, -33.434, -243.23, 1283.9, 13611.0, -93383.0),
    6: (-0.4424, -1.9139, 5.2082, 207.62, -672.58, -30922.0, 382950.0, -1457300.0),
    7: (2.369, 0.11735, -1.6228, -28.419, 404.69, -1969.6, 4419.6, -3778.8),
    8: (-0.74157, -0.2283, 1.1032, -14.874, 51.534, -25.985, -203.06, 307.89),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.43, None),  # 1
    (0.0, -0.43, None),
    (0.895, 0.728, 1.62),
    (2.237, 0.73, None),
    (5.548, 0.213, 1.62),  # 5
    (0.433, 0.609, None),
    (-1.976, 0.53, 1.62),
    (-0.685, 0.5, None),  # 8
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
