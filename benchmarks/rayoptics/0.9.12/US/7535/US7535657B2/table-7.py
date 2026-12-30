"""Zoom lens, 16 elements, 14.7 to 83.7453 mm, f/2.853 to 5.3334. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.74  # no value depends on it

POSITIONS = {  # d5, d14, d20, d22, d24, d30
    1: (1.0, 33.95, 2.621, 7.38, 2.56, 1.0),
    2: (23.94, 11.434, 4.514, 4.516, 4.355, 11.035),
    3: (47.327, 1.0, 1.8, 7.58, 9.304, 26.501),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.077e-05, -1.93e-08, 3.357e-11, -3.97e-14),
    15: (0.3501, -2.607e-05, -9.334e-08, 9.69e-10, -6.26e-12),
    16: (0.0, 1.816e-05, -8.468e-08, 1.16e-09, -6.83e-12),
    23: (0.0, 2.098e-05, -1.184e-07, 3.9e-09, 1.03e-11),
    24: (0.0215, 8.062e-07, -1.977e-07, 3.68e-09, 1.66e-11),
}  # fmt: skip


def rows(d5, d14, d20, d22, d24, d30):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (183.226, 1.5, 1.6477),  # 1
        (72.384, 4.0, 1.623),
        (172.155, 0.2, None),
        (69.943, 4.092, 1.7725),
        (298.241, d5, None),  # 5
        (95.817, 0.2, 1.5361),
        (69.272, 1.5, 1.883),
        (15.456, 7.474, None),
        (-97.927, 1.3, 1.7725),
        (40.837, 0.63, None),  # 10
        (39.617, 3.186, 1.9229),
        (-304.336, 2.793, None),
        (-25.835, 1.279, 1.835),
        (-34.463, d14, None),
        (19.823, 5.0, 1.618),  # 15
        (-42.552, 5.0, None),
        (0.0, 1.58, None),
        (60.961, 0.9, 1.9037),
        (12.616, 5.5, 1.618),
        (-32.237, d20, None),  # 20
        (-323.526, 1.0, 1.883),
        (32.23, d22, None),
        (64.803, 3.007, 1.5831),
        (-30.077, d24, None),
        (-15.089, 1.1, 1.835),  # 25
        (-33.111, 2.904, None),
        (-13.2, 1.2, 1.5209),
        (-23.078, 0.814, None),
        (200.0, 2.785, 1.9229),
        (-52.191, d30, None),  # 30
        (0.0, 2.82, 1.5168),
        (0.0, 1.0, None),
        (0.0, 0.5, 1.5567),
        (0.0, 1.0, None),  # 34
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
