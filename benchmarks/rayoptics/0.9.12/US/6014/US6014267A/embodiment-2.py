"""Zoom lens, 11 elements, 50 to 34 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d23
    1: (2.0, 15.118, -0.002874),
    2: (16.909, 8.809, -0.00183),
    3: (38.834, 2.5, -0.000995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.0, 2.4785e-06, 1.6525e-09, 2.3102e-12, 2.6012e-15),
    19: (0.0, 1.4686e-06, 1.3387e-09, -1.1972e-12, 1.3612e-15),
}  # fmt: skip


def rows(d6, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (106.908, 3.3, 1.497),  # 1
        (24.944, 7.3, None),
        (41.729, 4.8, 1.493),
        (38.766, 23.6, None),
        (-25.291, 7.3, 1.62041),  # 5
        (-27.691, d6, None),
        (-256.692, 3.0, 1.80518),
        (72.634, 8.8, 1.6779),
        (-72.634, 0.25, None),
        (54.148, 6.2, 1.6779),  # 10
        (-1697.908, d11, None),
        (0.0, 1.8, None),
        (-130.819, 2.7, 1.7545),
        (38.15, 5.5, 1.8335),
        (90.019, 52.0, None),  # 15
        (10234.368, 3.0, 1.84666),
        (66.033, 2.8, None),
        (81.606, 7.5, 1.493),
        (-120.968, 0.3, None),
        (76.088, 12.0, 1.497),  # 20
        (-56.82, 48.042, None),
        (0.0, 35.5, 1.5168),
        (0.0, d23, None),  # 23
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
