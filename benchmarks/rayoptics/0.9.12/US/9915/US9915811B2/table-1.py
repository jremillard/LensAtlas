"""US9915811B2/table-1: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 24.418, 4.73, 23.162, 66.645154),
    2: (35.0, 4.6, 38.8, 15.585, 9.698, 15.301, 74.506711),
    3: (43.87, 4.6, 32.2, 8.631, 17.061, 5.816, 83.992219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 3.017e-06, -1.883e-10, 1.208e-12, -3.174e-15),
    29: (0.0, -3.441e-06, 1.181e-09, -3.217e-12, 3.495e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.143, 2.68, (1.755, 52.3)),  # 1
        (27.2, 0.28, (1.52972, 42.7)),
        (23.398, 9.81, None),
        (94.152, 1.65, (1.72916, 54.7)),
        (33.886, 8.63, None),  # 5
        (-111.219, 2.0, (1.618, 63.4)),
        (46.602, 6.05, None),
        (53.98, 7.5, (1.59551, 39.2)),
        (-137.448, d9, None),
        (49.645, 3.98, (1.57501, 41.5)),  # 10
        (193.56, 1.82, None),
        (89.353, 1.5, (1.8061, 33.3)),
        (28.082, 7.08, (1.51633, 64.1)),
        (-120.51, 5.863, None),
        (90.623, 3.4, (1.48749, 70.2)),  # 15
        (-144.997, 1.73, None),
        (0.0, d17, None),  # 17: stop
        (-137.164, 1.5, (1.816, 46.6)),
        (32.237, 4.12, (1.68893, 31.1)),
        (-163.68, 1.64, None),  # 20
        (-131.661, 1.5, (1.834, 37.2)),
        (713.414, 0.3, None),
        (77.167, 1.67, (1.54814, 45.8)),
        (92.6, d24, None),
        (34.439, 5.59, (1.8, 29.9)),  # 25
        (-5000.0, 1.5, (1.801, 35)),
        (21.95, 11.54, (1.497, 81.6)),
        (-58.8, 0.75, None),
        (-3241.071, 0.2, (1.52972, 42.7)),
        (-3241.071, 1.5, (1.834, 37.2)),  # 30
        (33.728, 7.98, (1.48749, 70.2)),
        (-77.015, d32, None),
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
