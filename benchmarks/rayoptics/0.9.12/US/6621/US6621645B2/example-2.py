"""Wide-angle lens, 14 elements, 13.39818 to 13.433 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.67  # no value depends on it

POSITIONS = {  # object distance, d12, d17, d24
    1: (1e10, 6.97454, 3.66079, 38.02528),
    2: (387.5292, 6.72518, 3.41143, 38.524),
    3: (118.8044, 6.69378, 2.53774, 39.42909),
    4: (42.7863, 6.43616, 0.96888, 41.25557),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-0.0215, -1.3556e-05, 3.2774e-07, 0.0, -1.6952e-09, 0.0, -2.3641e-12, 0.0, -1.5471e-16, 0.0, -2.5927e-18, 0.0, 5.8654e-21),
    4: (-1.2302, 1.0414e-05, -1.0143e-05, 0.0, 1.1316e-07, 0.0, 8.58736e-10, 0.0, 2.3876e-12, 0.0, -4.1649e-15, 0.0, 3.1478e-18),
}  # fmt: skip


def rows(d12, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (80.5145, 2.0, 1.772789),  # 1
        (21.2709, 8.6441, None),
        (26.8136, 2.4, 1.796681),
        (12.4522, 9.2092, None),
        (36.2138, 2.5, 1.772789),  # 5
        (25.4097, 3.0282, None),
        (38.3479, 12.001, 1.58144),
        (-16.9894, 1.85, 1.7725),
        (18.3548, 8.0, 1.6727),
        (-1535.8467, 0.1, None),  # 10
        (38.7424, 4.0, 1.60342),
        (-148.7969, d12, None),
        (-42.3829, 2.7, 1.48749),
        (-24.5665, 0.1, None),
        (21.7191, 6.0, 1.49782),  # 15
        (-18.0871, 5.0, 1.840421),
        (214.6171, d17, None),
        (0.0, 1.0, None),
        (468.2634, 8.0, 1.748099),
        (23.6125, 5.5, 1.48749),  # 20
        (-16.2338, 0.1, None),
        (78.8775, 5.4206, 1.49782),
        (-13.6227, 1.0, 1.796681),
        (-50.395, d24, None),  # 24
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
out["bf_2"] = focus(lens)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
out["m_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
out["m_4"] = magnification(lens)
print(json.dumps(out))
