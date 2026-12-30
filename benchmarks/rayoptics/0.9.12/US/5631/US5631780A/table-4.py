"""Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d18
    1: (1e10, 3.9002, 37.9282),
    2: (716.8762, 3.0499, 38.7853),
    3: (174.8345, 0.6624, 41.2639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.1588, -1.0093e-05, -7.9479e-08, 2.418e-10, -1.3534e-12),
    14: (1.9622, 2.6082e-05, 4.3966e-08, -3.7737e-11, -1.3849e-14),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (46.5738, 2.0, 1.77279),  # 1
        (24.3546, 10.4557, None),
        (63.6858, 4.0, 1.80384),
        (141.8001, d4, None),
        (37.9726, 1.7, 1.6935),  # 5
        (18.6811, 6.1344, None),
        (109.6332, 10.0, 1.5168),
        (50.3712, 0.1, None),
        (28.3946, 10.0, 1.84042),
        (-41.4055, 5.0, 1.58913),  # 10
        (191.8857, 10.0, None),
        (-17.1388, 1.5, 1.86074),
        (120.7003, 4.5, 1.79631),
        (-35.7522, 0.1, None),
        (-367.629, 6.5, 1.7481),  # 15
        (-26.621, 0.05, None),
        (-61.3511, 5.0, 1.713),
        (-27.8327, d18, None),  # 18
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
