"""US9148575B2/example-3: zoom lens, 8 elements, 2.25 to 9.08 mm, f/1.46 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18
    1: (2.25, 1.46, 41.3, 13.17, 0.51, 1.402926),
    2: (4.78, 1.94, None, 4.37, 3.17, 1.404376),
    3: (9.08, 2.8, None, 0.66, 7.7, 1.398011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.1572e-03, -8.90259e-05, 1.50592e-06, 4.75512e-07),
    14: (0.0, 1.11284e-03, -9.90132e-05, 1.07057e-05, 4.75512e-07),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (9.957, 0.45, (1.883, 40.8)),  # 1
        (4.038, 2.63, None),
        (-9.237, 0.45, (1.6779, 50.7)),
        (27.184, 0.15, None),
        (10.952, 0.93, (1.95906, 17.5)),  # 5
        (39.88, d6, None),
        (0.0, 0.15, None),  # 7: stop
        (6.826, 1.68, (1.59522, 67.7)),
        (32.839, 0.15, None),
        (5.165, 2.62, (1.497, 81.5)),  # 10
        (-8.958, 0.4, (1.90366, 31.3)),
        (13.917, 0.72, None),
        (6.015, 2.6, (1.5311, 56)),
        (-6.094, 1.6, None),
        (-7.324, 0.5, (1.69895, 30.1)),  # 15
        (-36.247, d16, None),
        (0.0, 0.6, (1.51633, 64.1)),
        (0.0, d18, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
