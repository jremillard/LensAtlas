"""Wide-angle lens, 11 elements, 34.1413 mm, f/1.85683. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11, d12, d16
    1: (1e10, 5.7439, 4.0, 9.1921, 3.1853),
    2: (221.3238, 2.0995, 7.6445, 6.0059, 6.3715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 8.60806e-06, -2.3385e-09, 3.59347e-11, -7.01381e-14, 6.1254e-17),
    13: (-1.0, -3.09776e-05, -8.13151e-08, -2.38297e-10, 2.73111e-14, -1.2604e-14),
    16: (0.0, 4.53043e-07, -2.70015e-08, 4.55831e-11, -6.17207e-13, 1.2765e-15),
}  # fmt: skip


def rows(d8, d11, d12, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-1384.5606, 2.4, 1.51823),  # 1
        (22.7521, 19.5726, None),
        (-210.4727, 2.0, 1.60342),
        (34.8221, 11.0013, 1.83481),
        (-98.9663, 0.2, None),  # 5
        (41.5127, 8.8597, 1.83481),
        (-70.1358, 1.6, 1.64769),
        (41.7744, d8, None),
        (30.8554, 5.2069, 1.49782),
        (-344.9897, 1.2, 1.6727),  # 10
        (59.437, d11, None),
        (0.0, d12, None),
        (-128.3993, 1.8, 1.83481),
        (316.2495, 1.393, None),
        (98.6994, 10.2289, 1.49782),  # 15
        (-18.9378, d16, None),
        (-47.2364, 3.0654, 1.90265),
        (-35.8672, 5.9831, None),
        (-30.0877, 1.4, 1.688931),
        (-1077.5863, 14.3679, None),  # 20
        (0.0, 1.6, 1.5168),
        (0.0, 0.9778, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
