"""US8514496B2/table-9: zoom lens, 14 elements, 18.6 to 131.33 mm, f/3.6 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.6, 3.6, 38.46, 2.372, 19.0, 7.454, 37.374446),
    2: (70.11, 5.16, 11.14, 32.527, 6.648, 2.491, 60.519224),
    3: (131.33, 5.78, 6.03, 43.211, 1.94, 2.0, 69.72787),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.139e-05, -1.027e-07, 3.042e-10, -3.046e-13),
    26: (0.0, 5.093e-05, 1.846e-07, 5.705e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (135.134, 1.8, (1.84666, 23.8)),  # 1
        (60.679, 7.825, (1.5168, 64.2)),
        (-424.986, 0.173, None),
        (49.779, 5.037, (1.7725, 49.6)),
        (145.81, d5, None),  # 5
        (731.924, 0.2, (1.52972, 42.7)),
        (154.345, 1.25, (1.83481, 42.7)),
        (12.411, 5.501, None),
        (-37.96, 1.226, (1.83481, 42.7)),
        (49.0, 0.5, None),  # 10
        (29.3, 3.681, (1.84666, 23.8)),
        (-29.3, 0.692, None),
        (-19.578, 1.25, (1.7725, 49.6)),
        (-114.254, d14, None),
        (0.0, 0.7, None),  # 15: stop
        (57.277, 2.29, (1.48749, 70.4)),
        (-57.277, 0.5, None),
        (25.498, 3.367, (1.48749, 70.4)),
        (-104.456, 0.549, None),
        (-39.128, 1.3, (1.70154, 41.2)),  # 20
        (258.781, d21, None),
        (19.875, 5.396, (1.497, 81.6)),
        (-43.551, 2.009, None),
        (-143.308, 1.5, (1.8044, 39.6)),
        (15.843, 5.0, (1.58913, 61.2)),  # 25
        (-139.484, d26, None),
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
