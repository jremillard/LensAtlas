"""US9915811B2/table-55: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. RayOptics 0.9.12.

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
    1: (28.7, 4.6, 45.3, 21.417, 4.96, 25.165, 67.224821),
    2: (35.0, 4.6, 39.0, 12.373, 8.299, 16.21, 76.181258),
    3: (43.87, 4.6, 32.5, 5.438, 13.793, 5.816, 86.57571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.883e-06, -8.451e-10, -3.721e-13, -2.515e-15),
    29: (0.0, -3.131e-06, -4.836e-10, 2.992e-12, 1.824e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.215, 2.05, (1.804, 46.6)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.791, 7.42, None),
        (48.604, 1.65, (1.755, 52.3)),
        (26.347, 10.51, None),  # 5
        (-78.561, 1.8, (1.618, 63.4)),
        (49.1, 6.05, None),
        (55.131, 8.67, (1.60562, 43.7)),
        (-129.547, d9, None),
        (55.088, 4.36, (1.54072, 47.2)),  # 10
        (234.815, 2.15, None),
        (135.804, 1.5, (1.8, 29.9)),
        (28.463, 7.03, (1.59551, 39.2)),
        (-139.912, 6.058, None),
        (70.833, 3.73, (1.497, 81.6)),  # 15
        (-141.899, 1.71, None),
        (0.0, d17, None),  # 17: stop
        (-93.73, 1.5, (1.83481, 42.7)),
        (37.144, 4.69, (1.58144, 40.7)),
        (-59.43, 0.8, None),  # 20
        (-168.561, 1.5, (1.83481, 42.7)),
        (62.147, 0.94, None),
        (59.027, 2.5, (1.80518, 25.4)),
        (405.068, d24, None),
        (34.602, 6.82, (1.80518, 25.4)),  # 25
        (0.0, 1.5, (1.8, 29.9)),
        (21.95, 11.44, (1.497, 81.6)),
        (-61.136, 0.8, None),
        (-3333.333, 0.2, (1.52972, 42.7)),
        (-3333.333, 1.5, (1.801, 35)),  # 30
        (32.929, 7.59, (1.48749, 70.2)),
        (-98.355, d32, None),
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
