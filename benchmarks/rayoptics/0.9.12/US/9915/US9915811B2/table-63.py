"""US9915811B2/table-63: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. RayOptics 0.9.12.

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
    1: (28.7, 4.6, 44.6, 22.07, 4.47, 26.778, 65.855482),
    2: (35.0, 4.6, 38.7, 13.879, 8.004, 15.481, 74.808889),
    3: (43.87, 4.6, 32.4, 7.038, 11.297, 5.82, 87.853261),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.709e-06, -1.514e-09, -6.028e-13, -3.34e-15),
    29: (0.0, -2.632e-06, 4.566e-10, 3.709e-13, 2.249e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.615, 2.05, (1.79952, 42.2)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.385, 7.82, None),
        (43.68, 1.65, (1.8044, 39.6)),
        (24.96, 13.45, None),  # 5
        (-86.61, 2.2, (1.6779, 55.3)),
        (51.905, 4.79, None),
        (54.398, 7.39, (1.6668, 33)),
        (-177.664, d9, None),
        (84.841, 3.2, (1.72151, 29.2)),  # 10
        (314.128, 1.55, None),
        (65.84, 1.5, (1.80518, 25.4)),
        (27.531, 7.41, (1.58144, 40.7)),
        (-201.077, 5.166, None),
        (83.879, 3.58, (1.497, 81.6)),  # 15
        (-148.056, 1.72, None),
        (0.0, d17, None),  # 17: stop
        (-523.319, 1.5, (1.83481, 42.7)),
        (32.613, 4.6, (1.51742, 52.4)),
        (-90.712, 0.7, None),  # 20
        (-151.265, 1.5, (1.83481, 42.7)),
        (51.464, 0.96, None),
        (50.433, 2.53, (1.78472, 25.7)),
        (607.345, d24, None),
        (33.569, 5.65, (1.8, 29.9)),  # 25
        (0.0, 1.5, (1.801, 35)),
        (21.95, 11.32, (1.497, 81.6)),
        (-78.126, 0.81, None),
        (-2089.969, 0.2, (1.52972, 42.7)),
        (-2089.969, 2.23, (1.834, 37.2)),  # 30
        (31.062, 8.5, (1.497, 81.6)),
        (-67.07, d32, None),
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
