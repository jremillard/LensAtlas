"""Zoom lens, 13 elements, 1 to 28.171 mm, f/2.87 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d12, d15, d17, d20, d23, d25
    1: (0.148, 10.962, 0.359, 0.317, 3.384, 0.356, 2.09, 0.117854),
    2: (5.436, 2.949, 1.317, 1.734, 1.967, 1.36, 2.515, 0.117458),
    3: (9.256, 0.75, 0.839, 2.797, 0.904, 1.849, 3.076, 0.117015),
    4: (10.736, 0.396, 0.485, 3.151, 0.55, 3.788, 1.503, 0.109081),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.0, -0.00743296, -0.000286011, -6.02466e-05, 1.66653e-05),
    17: (0.0, -0.004058, 0.00110574, -0.00106782, 0.0),
    21: (-2.426127, 0.00452525, 0.00100273, -0.000763468, 0.000174763),
}  # fmt: skip


def rows(d5, d11, d12, d15, d17, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (18.6536, 0.277, 1.90366),  # 1
        (9.8484, 0.927, 1.497),
        (-54.3931, 0.04, None),
        (8.5725, 0.641, 1.603),
        (27.6416, d5, None),  # 5
        (13.5989, 0.139, 1.883),
        (2.0326, 1.044, None),
        (-7.8501, 0.119, 1.7725),
        (6.8087, 0.023, None),
        (3.752, 0.416, 1.94595),  # 10
        (9.1735, d11, None),
        (0.0, d12, None),
        (4.9316, 0.661, 1.6968),
        (-2.413, 0.119, 1.68893),
        (-4.8632, d15, None),  # 15
        (-5.5705, 0.119, 1.55332),
        (14.9629, d17, None),
        (4.3855, 0.434, 1.618),
        (-2.8631, 0.099, 1.59551),
        (2.4746, d20, None),  # 20
        (3.1282, 0.625, 1.618),
        (-3.0828, 0.109, 1.90366),
        (-5.2078, d23, None),
        (0.0, 0.184, 1.5168),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
