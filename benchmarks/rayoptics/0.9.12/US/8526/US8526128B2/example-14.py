"""Camera lens, 10 elements, 18.3 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.92  # no value depends on it

POSITIONS = {  # object distance, d10, d18
    1: (1e10, 5.03, 14.5),
    2: (200.0, 4.92, 16.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1284, 2.211e-05, -9.313e-07, 1.637e-08, -2.689e-10),
    18: (-27.846, -6.811e-05, 1.598e-06, -1.011e-08, 3.747e-11),
}  # fmt: skip


def rows(d10, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (23.74, 1.0, 1.4875),  # 1
        (8.45, 3.1, None),
        (20.93, 1.2, 1.8503),
        (39.97, 2.0, None),
        (-25.35, 1.3, 1.497),  # 5
        (-18.5, 0.1, None),
        (-18.19, 0.9, 1.6398),
        (14.61, 2.6, 1.883),
        (-38.52, 2.2, None),
        (0.0, d10, None),  # 10
        (22.62, 4.0, 1.883),
        (-16.98, 0.8, 1.6129),
        (31.37, 2.6, None),
        (-22.16, 0.8, 1.8467),
        (32.82, 3.4, 1.8348),  # 15
        (-28.49, 0.1, None),
        (-91.68, 2.0, 1.854),
        (-27.85, d18, None),
        (0.0, 2.5, 1.5168),
        (0.0, 0.49823, None),  # 20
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
