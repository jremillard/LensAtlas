"""US8970967B2/example-4: zoom lens, 14 elements, 10.21 to 21.3 mm, f/4 to 5.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d2, d7, d13, d17, d25
    1: (10.21, 4.0, 53.23, 14.57, 23.63, 1.24, 11.45, 34.8),
    2: (15.66, 4.72, 41.1, 14.94, 8.92, 6.94, 5.75, 43.11),
    3: (21.3, 5.42, 32.67, 12.41, 3.34, 10.97, 1.71, 51.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.59761e-05, -5.07871e-08, 8.0074e-11, -6.98422e-14, 2.71642e-17),
    5: (0.0, 1.04678e-05, -1.8051e-07, 3.73075e-10, 1.0691e-12, -1.17062e-14),
    25: (0.0, 2.53754e-05, 1.08679e-07, -2.9483e-10, 2.78323e-12, 5.57681e-15),
}  # fmt: skip


def rows(d2, d7, d13, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-559.121, 3.5, (1.58313, 59.4)),  # 1
        (18.959, d2, None),
        (-130.418, 1.3, (1.7725, 49.6)),
        (21.266, 0.1, (1.67271, 16.7)),
        (16.383, 2.72, None),  # 5
        (21.165, 5.22, (1.84666, 23.8)),
        (71.531, d7, None),
        (66.634, 1.25, (1.83481, 42.7)),
        (14.299, 3.4, (1.51742, 52.4)),
        (-274.364, 1.54, None),  # 10
        (0.0, 1.1, None),  # 11: stop
        (30.151, 1.79, (1.51823, 58.9)),
        (-34.255, d13, None),
        (-31.622, 0.8, (1.804, 46.6)),
        (42.866, 0.94, None),  # 15
        (35.291, 2.54, (1.84666, 23.8)),
        (-175.418, d17, None),
        (21.047, 5.58, (1.497, 81.5)),
        (-62.672, 1.0, (1.834, 37.2)),
        (37.505, 0.1, None),  # 20
        (32.789, 4.25, (1.43875, 94.9)),
        (-41.607, 0.15, None),
        (48.224, 1.0, (1.834, 37.2)),
        (15.535, 7.16, (1.48749, 70.2)),
        (-33.616, d25, None),  # 25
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
