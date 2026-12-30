"""Camera lens, 16 elements, 80.01 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d17, d22
    1: (1e10, 2.36, 12.55, 15.83, 6.67),
    2: (96.984, 12.95, 1.96, 1.49, 21.01),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, -1.25195e-06, 2.08996e-08, 1.6381e-10),
}  # fmt: skip


def rows(d11, d16, d17, d22):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (431.764, 4.15, 1.92286),  # 1
        (-145.639, 0.3, None),
        (68.676, 3.95, 1.72916),
        (379.941, 2.57, None),
        (-157.036, 1.38, 1.92286),  # 5
        (50.756, 2.95, None),
        (96.198, 1.48, 1.92286),
        (55.437, 5.02, 1.72916),
        (-114.3, 1.32, None),
        (35.984, 3.56, 1.883),  # 10
        (153.148, d11, None),
        (1148.973, 1.14, 2.001),
        (33.252, 2.03, None),
        (-488.085, 1.35, 1.91082),
        (22.472, 4.1, 1.92286),  # 15
        (-5725.23, d16, None),
        (0.0, d17, None),
        (70.133, 2.78, 1.56873),
        (-126.945, 0.5, None),
        (62.985, 5.52, 1.48749),  # 20
        (-19.354, 1.5, 1.89286),
        (-28.793, d22, None),
        (-37.862, 3.35, 1.963),
        (-20.215, 1.2, 1.48749),
        (405.417, 12.67, None),  # 25
        (-16.038, 2.0, 1.8),
        (142.954, 0.2, None),
        (58.703, 8.01, 1.60311),
        (-39.176, 13.73, None),  # 29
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
print(json.dumps(out))
