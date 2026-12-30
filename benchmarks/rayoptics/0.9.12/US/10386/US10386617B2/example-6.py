"""Camera lens, 21 elements, 397.04 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -4.43936e-12, 4.7151e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (211.558, 10.7, 1.48749),  # 1
    (-8057.967, 57.52, None),
    (84.86, 11.9, 1.48749),
    (266.991, 0.2, 1.63387),
    (271.245, 0.0, 1001.0),  # 5
    (271.251, 0.2, 1.69534),
    (270.593, 43.87, None),
    (-1517.345, 3.2, 1.68893),
    (55.75, 10.3, 1.48749),
    (-325.599, 3.11, None),  # 10
    (58.912, 8.53, 1.51633),
    (-3194.168, 2.8, 1.72342),
    (49.278, 5.23, None),
    (61.445, 10.0, 1.7552),
    (-60.399, 2.65, 1.7495),  # 15
    (156.687, 4.0, None),
    (0.0, 19.0, None),
    (275.605, 2.1, 1.8081),
    (-116.568, 0.85, 1.83481),
    (37.923, 28.52, None),  # 20
    (32.776, 1.0, 1.92286),
    (24.27, 5.0, 1.51742),
    (-104.847, 3.6, None),
    (323.397, 3.0, 1.8081),
    (-39.947, 0.9, 1.6968),  # 25
    (25.407, 3.94, None),
    (-50.154, 0.9, 1.7725),
    (50.515, 3.3, None),
    (59.037, 6.9, 1.7552),
    (-22.127, 2.0, 1.92286),  # 30
    (-80.94, 0.2, None),
    (60.161, 7.92, 1.60342),
    (-27.717, 2.2, 1.92286),
    (-44.602, 33.04, None),  # 34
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
