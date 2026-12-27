"""US12625353B2/example-6: zoom lens, 10 elements, 14.4 to 29.1 mm, f/4.1 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17
    1: (14.4, 4.1, 43.43, 20.42, 1.45, 1.75),
    2: (20.26, 5.11, None, 12.64, 1.83, 9.14),
    3: (29.1, 6.4, None, 4.87, 4.99, 13.76),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.986026, 8.02238e-05, 1.02101e-07, 1.2611e-09),
    16: (0.0, 1.91375e-04, 4.24667e-06, -7.26056e-08),
    17: (0.0, 1.29126e-04, 2.06861e-06, -4.10995e-08),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (803.531, 1.0, (1.804, 46.5)),  # 1
        (9.701, 3.98, None),
        (15.152, 2.72, (1.85478, 24.8)),
        (26.245, d4, None),
        (127.703, 1.7, (1.6516, 58.5)),  # 5
        (-66.256, 4.27, None),
        (33.71, 3.14, (1.72, 42)),
        (-10.341, 1.01, (1.8061, 33.3)),
        (-62.644, 2.03, None),
        (0.0, 4.41, None),  # 10: stop
        (23.914, 1.5, (1.83481, 42.7)),
        (10.631, 4.44, (1.497, 81.5)),
        (-21.854, d13, None),
        (13.78, 0.8, (1.85478, 24.8)),
        (10.678, 4.14, None),  # 15
        (-9.868, 2.0, (1.5311, 55.9)),
        (-13.822, d17, None),
        (-26.595, 2.0, (1.90366, 31.3)),
        (-19.72, 16.22, None),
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
