"""Camera lens, 15 elements, 93 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d19
    1: (1e10, 21.14, 4.06),
    2: (701.68, 1.5, 23.7),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.42661e-06, 3.60279e-10, -3.34599e-14),
}  # fmt: skip


def rows(d5, d19):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (106.769, 5.74, 1.90043),  # 1
        (280.0, 0.4, None),
        (129.732, 10.61, 1.43875),
        (-251.899, 2.8, 1.65412),
        (97.964, d5, None),  # 5
        (55.085, 8.25, 1.59522),
        (149.675, 0.4, None),
        (46.556, 10.36, 1.59522),
        (253.783, 7.2, None),
        (163.651, 2.0, 1.72047),  # 10
        (30.087, 11.02, None),
        (0.0, 4.18, None),
        (-127.698, 1.49, 1.6727),
        (48.792, 1.0, 1.60401),
        (63.573, 7.43, 1.883),  # 15
        (-509.809, 1.89, None),
        (-235.047, 1.58, 1.61293),
        (59.972, 8.5, 1.91082),
        (-149.349, d19, None),
        (86.166, 8.5, 1.883),  # 20
        (-44.007, 1.67, 1.64769),
        (70.813, 6.76, None),
        (-44.658, 1.8, 1.59551),
        (-1491.939, 0.5, None),
        (142.767, 3.8, 1.90043),  # 25
        (-241.815, 11.94, None),
        (0.0, 2.3, 1.51633),
        (0.0, 1.0, None),  # 28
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
