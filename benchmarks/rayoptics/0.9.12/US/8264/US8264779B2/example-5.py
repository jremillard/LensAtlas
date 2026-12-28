"""US8264779B2/example-5: zoom lens, 19 elements, 8.01 to 144.84 mm, f/1.85 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d22, d29, d34
    1: (8.01, 1.85, 34.85, 1.02, 38.88, 13.54, 1.24, 5.07, 11.85),
    2: (14.8, 2.7, 23.27, 12.8, 19.29, 16.26, 6.33, 7.23, 12.82),
    3: (144.84, 4.0, 2.52, 49.45, 1.93, 1.9, 1.39, 28.32, 6.81),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    9: (0.385868, -1.16222e-05, -1.19955e-05, -1.54256e-06, -3.85955e-07, 1.20701e-07, -3.5488e-09, -2.02162e-09, 1.24378e-10, 1.19748e-11, -1.01844e-12),
    16: (-0.592251, 5.74452e-06, 1.02794e-05, 5.33288e-07, -7.96373e-08, 1.59397e-08, -5.94394e-10, -1.25889e-10, 1.36279e-11, 1.19434e-13, -3.71603e-14),
    18: (-11.8494, -4.48209e-06, 3.38818e-05, 1.09558e-06, -6.01722e-07, 3.19549e-08, 2.86983e-09, -3.09651e-10, 6.80677e-12, -2.00738e-12, 2.00545e-13),
    25: (23.4648, -1.14827e-05, 1.02882e-05, -1.86495e-06, 7.81557e-08, 3.17929e-08, 2.01591e-09, -1.75337e-09, 1.40354e-10, 5.68438e-12, -7.03481e-13),
    30: (-0.922698, 1.65294e-05, 3.15687e-06, -9.80708e-08, 3.3834e-07, -3.12862e-08, -2.76705e-09, 3.41496e-10, 8.25106e-12, 1.44036e-12, -2.40803e-13),
}  # fmt: skip


def rows(d7, d14, d15, d22, d29, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.562, 1.7, (2.0033, 28.3)),  # 1
        (56.398, 6.2, (1.43875, 95)),
        (394.511, 0.1, None),
        (88.215, 3.1, (1.43875, 95)),
        (334.269, 0.1, None),  # 5
        (53.16, 4.6, (1.5924, 68.3)),
        (260.787, d7, None),
        (4745.268, 0.85, (1.883, 40.8)),
        (14.107, 7.09, None),
        (-33.494, 3.0, (1.86148, 25.7)),  # 10
        (-15.886, 0.65, (1.741, 52.6)),
        (45.602, 0.87, None),
        (32.484, 2.65, (1.86148, 25.7)),
        (176.422, d14, None),
        (0.0, d15, None),  # 15: stop
        (14.929, 4.5, (1.816, 46.6)),
        (69.52, 2.95, None),
        (30.638, 1.0, (2.0033, 28.3)),
        (11.991, 1.96, None),
        (16.897, 0.8, (1.80809, 22.8)),  # 20
        (14.775, 4.5, (1.497, 81.5)),
        (-64.881, d22, None),
        (-36.839, 0.8, (1.497, 81.5)),
        (51.149, 0.8, None),
        (138.113, 1.1, (1.94595, 18)),  # 25
        (75.926, 0.73, None),
        (54.631, 1.0, (1.497, 81.5)),
        (52.329, 2.5, (1.816, 46.6)),
        (-52.132, d29, None),
        (21.501, 2.0, (1.48749, 70.2)),  # 30
        (45.804, 1.5, None),
        (-87.396, 3.6, (1.497, 81.5)),
        (-19.375, 0.65, (1.834, 37.2)),
        (-34.0, d34, None),
        (0.0, 2.46, (1.51633, 64.1)),  # 35
        (0.0, 1.08, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
