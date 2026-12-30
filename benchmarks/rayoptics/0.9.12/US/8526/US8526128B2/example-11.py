"""Camera lens, 9 elements, 18.3 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d8, d16
    1: (1e10, 4.46, 14.1),
    2: (200.0, 3.85, 15.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    3: (16.511, 1.057e-05, -8.295e-07, 3.194e-08, -4.098e-10, -1.55e-12, 7.232e-14, -6.999e-16, -5.662e-18),
    15: (0.0, -9.157e-05, 1.096e-06, -5.305e-08, 1.237e-09, -1.839e-11, 1.517e-13, -5.705e-16, 3.284e-19),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (23.72, 1.1, 1.6516),  # 1
        (9.52, 3.4, None),
        (59.04, 1.7, 1.8061),
        (-90.61, 1.1, None),
        (-18.02, 0.9, 1.6129),  # 5
        (13.37, 3.0, 1.8348),
        (-29.58, 2.2, None),
        (0.0, d8, None),
        (21.55, 4.3, 1.8348),
        (-13.34, 0.8, 1.575),  # 10
        (31.58, 2.9, None),
        (-16.16, 0.8, 1.8467),
        (31.25, 3.9, 1.8348),
        (-19.67, 0.1, None),
        (-181.46, 2.0, 1.854),  # 15
        (-41.88, d16, None),
        (0.0, 2.5, 1.5168),
        (0.0, 0.44735, None),  # 18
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
