"""US12572003B2/example-4: zoom lens, 31 elements, 14.3 to 1286.99 mm, f/2.95 to 6.77. RayOptics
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
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d14, d24, d30, d35
    1: (14.3, 2.95, 21.04, 3.81, 345.01, 5.5, 2.96),
    2: (135.66, 2.95, 2.32, 159.26, 145.23, 7.31, 45.47),
    3: (1286.99, 6.77, 0.24, 199.11, 2.0, 9.23, 146.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (14.7809, -4.82145e-06, -1.63377e-09, -7.31291e-13, -1.0425e-15, -2.55286e-18),
    26: (216.39, 3.40866e-07, -7.19151e-12, 1.66846e-14, -7.74881e-18, 2.37323e-21),
    35: (-9698440000000.0, 2.83089e-07, 1.13389e-10, -1.1433e-13, 1.18936e-16, -5.0212e-20),
}  # fmt: skip


def rows(d14, d24, d30, d35):
    """Surfaces 1 to 60: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (726.264, 6.0, (1.755, 52.3)),  # 1
        (278.729, 2.23, None),
        (277.824, 28.23, (1.43387, 95.1)),
        (-573.275, 3.81, None),
        (-798.431, 6.0, (1.72916, 54.7)),  # 5
        (468.971, 1.0, None),
        (419.612, 21.72, (1.43387, 95.1)),
        (-598.982, 30.81, None),
        (312.689, 22.46, (1.43387, 95.1)),
        (-1808.073, 0.25, None),  # 10
        (308.097, 13.75, (1.43387, 95.1)),
        (1020.309, 4.52, None),
        (179.222, 12.24, (1.43875, 94.7)),
        (286.822, d14, None),
        (-651.2, 1.4, (1.6993, 51.1)),  # 15
        (35.918, 4.27, None),
        (55.389, 14.46, (1.6131, 44.4)),
        (-32.695, 1.3, (1.59522, 67.7)),
        (40.943, 4.57, None),
        (71.959, 1.3, (1.63858, 55.2)),  # 20
        (46.624, 6.82, (1.673, 38.3)),
        (-1545.6, 2.59, None),
        (-87.208, 1.2, (1.59522, 67.7)),
        (111.316, d24, None),
        (86.468, 9.4, (1.59522, 67.7)),  # 25
        (-1557.577, 5.64, None),
        (110.201, 10.86, (1.43875, 94.9)),
        (-167.754, 0.47, None),
        (-537.418, 2.6, (1.6131, 44.4)),
        (69.114, d30, None),  # 30
        (84.887, 11.56, (1.43875, 94.9)),
        (-142.382, 0.5, None),
        (-544.391, 2.5, (1.6131, 44.4)),
        (244.251, 4.47, (1.59522, 67.7)),
        (0.0, d35, None),  # 35
        (0.0, 3.16, None),  # 36: stop
        (338.696, 1.4, (1.43875, 94.9)),
        (32.281, 0.5, None),
        (24.995, 4.24, (1.6134, 44.3)),
        (53.451, 4.69, None),  # 40
        (-92.687, 1.4, (1.43875, 94.9)),
        (31.092, 8.62, None),
        (36.989, 6.98, (1.43875, 94.9)),
        (-42.288, 3.44, None),
        (-47.389, 1.6, (2.001, 29.1)),  # 45
        (20.935, 6.98, (1.85478, 24.8)),
        (-101.285, 27.92, None),
        (-4463.147, 8.84, (1.43875, 94.9)),
        (-28.182, 1.47, None),
        (-29.887, 1.8, (1.64, 60.1)),  # 50
        (125.196, 5.88, (1.59522, 67.7)),
        (-49.014, 0.6, None),
        (141.937, 4.44, (1.59551, 39.2)),
        (-61.689, 1.8, (1.95375, 32.3)),
        (-302.355, 1.0, None),  # 55
        (207.498, 6.17, (1.43875, 94.9)),
        (-103.658, 19.65, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 13.29, None),  # 60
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
