"""US9823452B2/example-8: zoom lens, 9 elements, 14.27 to 41.17 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d6, d12, d18
    1: (14.27, 3.6, 40.355, 8.0, 9.03, 5.6, 1.26),
    2: (24.26, 4.5, None, 6.35, 4.1, 2.93, 11.48),
    3: (41.17, 5.8, None, 4.97, 1.0, 1.0, 27.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -4.13906e-05, -8.9055e-08, -3.97702e-09, 3.2658e-11, -2.31006e-13),
    7: (0.0, -6.61462e-05, 9.10274e-08, 0.0, 0.0, 0.0),
    8: (0.225, 6.99593e-05, 1.969e-08, 0.0, 0.0, 0.0),
    17: (0.0, 8.84124e-05, 7.38725e-07, 0.0, 0.0, 0.0),
    18: (0.0, 2.08683e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d6, d12, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.483, 1.8, (1.76802, 49.24)),  # 1
        (12.316, 4.4, None),
        (17.751, 2.8, (1.84666, 23.78)),
        (33.966, d4, None),
        (-16.5, 1.2, (1.883, 40.76)),  # 5
        (-34.698, d6, None),
        (12.895, 2.8, (1.72903, 54.04)),
        (-32.267, 1.3, None),
        (0.0, 3.79, None),  # 9: stop
        (109.18, 1.0, (2.001, 29.13)),  # 10
        (8.803, 3.9, (1.497, 81.54)),
        (-13.725, d12, None),
        (-22.021, 1.5, (1.51742, 52.43)),
        (-119.884, 1.2, None),
        (121.348, 4.0, (1.84666, 23.78)),  # 15
        (-24.716, 3.3, None),
        (-11.793, 1.5, (1.61881, 63.85)),
        (-184.374, d18, None),
        (0.0, 2.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
