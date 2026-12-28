"""US11143852B2/embodiment-3: zoom lens, 20 elements, 28.8 to 193.929 mm, f/2.9 to 5.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d24, d29, d31, d37
    1: (28.8003, 2.8982, 37.0367, 0.8, 24.8447, 1.4907, 6.6157, 4.6632, 8.9747, 13.4998),
    2: (75.0027, 4.5018, 15.3644, 21.8724, 9.6041, 4.5549, 3.5515, 4.9482, 8.6898, 31.3089),
    3: (193.9288, 5.7528, 6.121, 50.6988, 1.7762, 7.0064, 1.1, 1.3034, 12.3345, 41.6697),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.11737e-06, 7.19073e-10, -1.04952e-11, 3.44628e-14, 0.0),
    15: (0.8177, -6.08206e-06, 2.68573e-08, 3.62072e-11, -1.38597e-13, 5.64966e-15),
    16: (0.0, -1.55722e-06, 3.17267e-08, 1.05195e-10, -6.46114e-13, 7.81993e-15),
    28: (-0.4515, -1.96769e-05, 3.02593e-09, 1.65183e-10, -2.0613e-12, 4.64386e-15),
    29: (-1.4863, 2.82074e-06, -4.69572e-08, 1.8202e-10, -1.2146e-12, -4.72267e-16),
    31: (0.0, -9.57691e-06, 7.26474e-09, 2.57523e-10, -2.29565e-12, 1.06894e-14),
}  # fmt: skip


def rows(d5, d13, d21, d24, d29, d31, d37):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.7418, 1.2, (1.85478, 24.8)),  # 1
        (55.0925, 7.1178, (1.497, 81.61)),
        (-2576.0254, 0.2, None),
        (67.9905, 3.3979, (1.59349, 67)),
        (131.2902, d5, None),  # 5
        (81.8222, 1.1, (1.8707, 40.73)),
        (17.3549, 7.3619, None),
        (-46.9936, 0.8, (1.8707, 40.73)),
        (55.3112, 0.15, None),
        (37.6433, 6.1652, (1.85478, 24.8)),  # 10
        (-32.964, 0.9561, None),
        (-26.2287, 0.9, (1.83481, 42.72)),
        (-101.7927, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (37.1604, 2.7113, (1.6935, 53.18)),  # 15
        (132.8507, 0.2, None),
        (38.919, 3.0811, (1.60311, 60.69)),
        (682.826, 0.2, None),
        (42.5438, 0.8, (1.8, 29.84)),
        (17.2829, 5.3715, (1.59282, 68.62)),  # 20
        (-174.6671, d21, None),
        (-85.1322, 0.8, (1.788, 47.37)),
        (21.4134, 2.9687, (1.85478, 24.8)),
        (58.4808, d24, None),
        (51.7474, 0.8, (1.90366, 31.31)),  # 25
        (17.9175, 2.8921, (1.497, 81.61)),
        (43.1221, 0.2, None),
        (20.7365, 5.6905, (1.59201, 67.02)),
        (-28.6011, d29, None),
        (190.9486, 0.9, (1.59201, 67.02)),  # 30
        (20.2337, d31, None),
        (36.8017, 7.0403, (1.60342, 38.03)),
        (-31.9447, 0.2, None),
        (-58.6191, 0.9, (1.883, 40.8)),
        (340.8507, 4.3067, None),  # 35
        (-24.4531, 1.0, (1.8042, 46.5)),
        (-104.9522, d37, None),
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
