"""Zoom lens, 22 elements, 28.8657 to 193.9232 mm, f/3.8225 to 6.5351. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27, d30, d35, d37
    1: (0.5, 20.6052, 4.1332, 7.24, 2.9634, 14.4998, 1.17),
    2: (16.7096, 10.3273, 1.6019, 8.1893, 10.3456, 20.7471, 1.15),
    3: (48.718, 0.5, 0.5, 1.9552, 24.9615, 34.1722, 1.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.36961e-06, 4.46352e-09, 1.22928e-11, -1.36605e-13, 6.05277e-16),
    14: (0.0, -1.01455e-05, -1.79636e-09, -7.09159e-12, 4.3428e-13, 0.0),
    28: (0.0, 2.09519e-07, 1.46615e-08, 2.65729e-10, 1.9225e-12, 0.0),
    33: (0.0, 2.43612e-05, 2.43784e-08, 1.91482e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d27, d30, d35, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (84.0016, 0.8, 2.001),  # 1
        (61.5145, 7.9823, 1.497),
        (23320.63, 0.2, None),
        (60.6167, 6.1743, 1.497),
        (297.8443, d5, None),  # 5
        (87.9229, 0.3, 1.5146),
        (89.4256, 1.0, 1.72916),
        (16.1434, 5.1949, None),
        (-79.1628, 0.8, 1.72916),
        (16.8728, 5.4251, 1.85026),  # 10
        (-106.3715, 2.5199, None),
        (-20.8969, 0.8, 1.72916),
        (-43.5829, 0.2, 1.5146),
        (-43.5829, d14, None),
        (0.0, 1.0, None),  # 15
        (28.256, 0.8014, 1.95375),
        (16.0508, 5.4448, 1.497),
        (-15.1221, 0.8, 1.72916),
        (-50.5731, 0.1999, None),
        (26.0822, 3.908, 1.85478),  # 20
        (55.7794, d21, None),
        (79.1543, 4.5529, 1.497),
        (-19.5554, 0.8, 1.881),
        (-26.8748, 0.2, None),
        (33.2168, 0.9118, 2.001),  # 25
        (12.3234, 5.9647, 1.62004),
        (-151.5275, d27, None),
        (345.2373, 0.2, 1.5146),
        (384.5543, 0.8, 1.497),
        (23.7273, d30, None),  # 30
        (101.4632, 4.4181, 1.54072),
        (-40.2031, 8.0951, None),
        (-17.6762, 0.2, 1.5146),
        (-21.1807, 1.0, 1.48749),
        (-249.7905, d35, None),  # 35
        (0.0, 2.5, 1.5168),
        (0.0, d37, None),  # 37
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
