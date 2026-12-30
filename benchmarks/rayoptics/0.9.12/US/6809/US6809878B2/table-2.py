"""Zoom lens, 6 elements, 5.97 to 11.37 mm, f/2.93 to 4.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.3  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13
    1: (13.617, 4.424, 1.206, 1.0),
    2: (8.688, 6.973, 1.406, 1.0),
    3: (6.544, 9.921, 1.206, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-16.548849, -0.000307922, 9.37136e-06, -1.50174e-06, 1.042677e-07),
    6: (-3.713252, -0.0002450954, 9.50207e-06, 1.6916e-07, 1.01099e-07),
    10: (0.049786, -0.000614629, 1.08338e-05, -3.21961e-07, -1.08245e-07),
    11: (-1.593289, -0.000397357, 1.01289e-05, -8.08107e-07, -5.73008e-08),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (61.519, 2.0, 1.84666),  # 1
        (-34.975, 0.7, 1.7433),
        (8.239, d3, None),
        (0.0, 0.6, None),
        (45.508, 1.5, 1.60602),  # 5
        (-11.062, 0.2, None),
        (5.36, 2.65, 1.834),
        (-5.36, 1.0, 1.76182),
        (3.277, d9, None),
        (17.7, 2.25, 1.60602),  # 10
        (-11.366, d11, None),
        (0.0, 1.7, 1.5168),
        (0.0, d13, None),  # 13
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
