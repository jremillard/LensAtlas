"""Camera lens, 7 elements, 30.58 to 22.78 mm, f/3.56 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d12
    1: (1e10, 1.8, 20.76),
    2: (54.957, 8.03, 14.53),
    3: (23.921, 15.76, 6.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.76681e-05, 5.98e-07, -1.5278e-08, 1.43938e-10),
    2: (-1.928, 0.000134322, -4.22036e-08, -1.92115e-08, 2.61862e-10),
    9: (0.0, -2.91531e-05, -1.57669e-07, 4.01153e-09, -6.93487e-11),
    10: (0.0, 6.90386e-05, 1.92499e-07, -2.21848e-09, -4.27557e-12),
    11: (0.0, -1.30994e-05, 1.29625e-06, -3.73529e-08, 3.33059e-10),
    12: (0.0, -1.62184e-05, 1.04955e-06, -3.25661e-08, 2.89548e-10),
}  # fmt: skip


def rows(d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-93.408, 1.2, 1.58913),  # 1
        (9.578, 1.31, None),
        (14.081, 2.89, 1.72342),
        (-41.422, 3.77, None),
        (0.0, 7.0, None),  # 5
        (-8.131, 0.8, 1.76182),
        (-58.304, 3.21, 1.7859),
        (-12.09, 0.1, None),
        (30.612, 4.36, 1.497),
        (-13.083, d10, None),  # 10
        (-151.046, 1.0, 1.53071),
        (16.484, d12, None),
        (588.028, 3.22, 1.90043),
        (-43.923, 15.44, None),
        (0.0, 6.08, 1.51633),  # 15
        (0.0, 0.75, None),  # 16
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
