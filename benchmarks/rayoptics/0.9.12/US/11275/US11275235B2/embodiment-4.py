"""Zoom lens, 24 elements, 18.51 to 55 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.93  # no value depends on it

POSITIONS = {  # d15, d22, d25, d27
    1: (1.0, 31.61, 10.14, 21.42),
    2: (37.24, 6.7, 12.08, 8.15),
    3: (56.75, 5.42, 1.0, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.94842e-07, 1.79495e-10, 1.40309e-13, -1.3194e-15, 1.53661e-18, -6.12614e-22),
    8: (0.0, 2.68033e-07, -1.86648e-10, -6.25948e-14, -1.06655e-15, 1.62179e-18, -7.86757e-22),
    16: (0.0, 3.55414e-07, -2.33358e-09, 4.31894e-12, 2.86808e-14, -2.54131e-16, 4.54673e-19),
    29: (0.0, -1.37368e-06, -2.49902e-10, -1.28552e-12, 4.37565e-17, 2.31111e-18, 0.0),
}  # fmt: skip


def rows(d15, d22, d25, d27):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (91.225, 3.0, 2.001),  # 1
        (33.874, 17.11, None),
        (-65.901, 2.0, 1.78336),
        (1279.115, 0.08, None),
        (71.033, 4.03, 1.85896),  # 5
        (134.669, 2.0, None),
        (193.364, 9.0, 1.43875),
        (-80.864, 5.05, None),
        (837.363, 1.47, 1.70585),
        (43.326, 10.18, 1.43385),  # 10
        (945.397, 0.08, None),
        (102.305, 7.29, 1.816),
        (-175.018, 1.0, None),
        (189.34, 4.67, 1.883),
        (-233.855, d15, None),  # 15
        (53.989, 0.92, 1.75501),
        (24.603, 7.26, None),
        (-48.174, 0.7, 1.48563),
        (63.72, 1.5, None),
        (70.249, 0.7, 1.9068),  # 20
        (23.325, 6.4, 2.00294),
        (251.391, d22, None),
        (-31.606, 0.7, 1.963),
        (-158.404, 4.06, 1.92286),
        (-41.584, d25, None),  # 25
        (102.477, 5.0, 1.43875),
        (-114.788, d27, None),
        (0.0, 1.01, None),
        (34.513, 6.26, 1.883),
        (198.885, 0.5, None),  # 30
        (74.529, 6.18, 1.59551),
        (-50.3, 1.27, 1.74597),
        (33.274, 0.5, None),
        (28.557, 7.52, 1.43385),
        (-189.712, 0.5, None),  # 35
        (31.434, 0.73, 2.0054),
        (16.871, 8.06, 1.43385),
        (232.052, 19.58, None),
        (-24.921, 1.33, 1.902),
        (25.263, 6.79, 1.78336),  # 40
        (-60.026, 0.5, None),
        (39.856, 3.0, 2.0017),
        (134.596, 12.94, None),  # 43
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
