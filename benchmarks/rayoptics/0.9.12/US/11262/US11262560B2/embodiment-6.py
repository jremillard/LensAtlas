"""Infrared lens with four plastic lenses, 4 elements, 2.13 mm, f/1.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.5539, -0.073183, 0.74812, -2.9382, 5.9951, -7.0432, 3.6532, -0.55724),
    4: (44.217, 0.03759, -0.78659, 1.6492, -3.0834, 3.7445, -2.4191, 0.61981),
    5: (1.9654, 0.23977, -1.2668, 4.9472, -9.1729, 10.124, -6.1045, 1.5413),
    6: (0.72181, 0.34334, -0.88049, 3.4713, -5.8989, 6.6746, -4.5191, 1.1861),
    7: (2.3708, 0.56999, -0.68191, -1.2507, 8.5421, -16.813, 16.284, -6.3432),
    8: (-1.2035, -0.28058, 1.7406, -6.2547, 13.265, -15.684, 9.7672, -2.3563),
    9: (-17.178, -0.38482, 0.51407, -4.5068, 16.125, -28.312, 24.529, -8.5204),
    10: (-10.298, 0.20857, -1.6207, 3.5327, -4.3409, 3.0474, -1.1422, 0.1746),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (0.0, -0.05, None),
    (1.359, 0.624, 1.6228),
    (7.265, 0.107, None),
    (-2.34, 0.335, 1.6228),  # 5
    (-1.7, 0.231, None),
    (-1.689, 0.349, 1.6228),
    (-1.55, 0.038, None),
    (1.135, 0.328, 1.6228),
    (0.867, 0.341, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.45, None),  # 12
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
