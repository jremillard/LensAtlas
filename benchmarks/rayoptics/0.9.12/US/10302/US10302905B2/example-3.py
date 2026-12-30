"""Camera lens, 10 elements, 104.99 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d20
    1: (1e10, 20.0, 36.16199),
    2: (3042.6662, 15.14465, 41.01735),
    3: (860.2021, 5.15469, 51.0073),
}

ASPHERES = {  # surface: K, A4, A6
    9: (1.8015, -3.3309e-06, -2.52847e-09),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (67.1932, 13.533, 1.59201),  # 1
        (359.2303, 0.1, None),
        (57.5687, 6.5, 1.433852),
        (68.1172, 0.1, None),
        (45.4209, 14.9, 1.433852),  # 5
        (957.1515, 1.5952, None),
        (1254459.13, 2.7917, 1.57501),
        (31.8163, d8, None),
        (42.2905, 3.0, 1.5168),
        (49.3064, 8.46, None),  # 10
        (0.0, 8.0, None),
        (-38.2116, 1.2, 1.60342),
        (48.6139, 1.1, None),
        (79.1234, 5.2, 1.755),
        (-64.0912, 0.1, None),  # 15
        (-158.4057, 4.0, 1.59319),
        (-41.0735, 2.6, None),
        (-24.626, 1.2, 1.58144),
        (97.9805, 6.2, 1.883),
        (-36.0234, d20, None),  # 20
        (0.0, 2.0, 1.5168),
        (0.0, 1.05592, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
