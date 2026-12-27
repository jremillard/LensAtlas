"""US12625353B2/example-9: zoom lens, 12 elements, 20.6 to 48.5 mm, f/4.1 to 5.88. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d17, d19, d21
    1: (20.6, 4.1, 46.39, 27.59, 1.87, 8.0, 1.0),
    2: (31.63, 5.2, None, 15.18, 1.0, 8.87, 13.41),
    3: (48.5, 5.88, None, 2.76, 2.8, 7.06, 25.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.21287e-06, -3.14036e-09, 4.98296e-11),
    4: (0.0, -1.07881e-05, -4.82882e-09, 3.27804e-11),
    20: (0.0, -8.73827e-05, 8.9956e-08, 8.68479e-10),
    21: (0.0, -9.07138e-05, 3.54526e-08, -2.60413e-10),
}  # fmt: skip


def rows(d6, d17, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.975, 1.0, (1.90043, 37.4)),  # 1
        (19.088, 8.42, None),
        (-122.965, 1.0, (1.497, 81.5)),
        (22.025, 3.28, None),
        (27.492, 5.0, (1.85025, 30.1)),  # 5
        (75.03, d6, None),
        (389.049, 4.0, (1.618, 63.4)),
        (-55.585, 1.0, None),
        (22.126, 4.47, (1.6425, 58.4)),
        (-24.638, 1.21, (1.804, 46.5)),  # 10
        (185.238, 4.57, None),
        (0.0, 3.8, None),  # 12: stop
        (32.366, 1.5, (1.90043, 37.4)),
        (11.698, 3.32, (1.59282, 68.6)),
        (-97.476, 0.15, None),  # 15
        (35.347, 1.24, (1.90043, 37.4)),
        (109.671, d17, None),
        (41.899, 0.8, (1.62588, 35.7)),
        (13.676, d19, None),
        (-195.423, 3.0, (1.5311, 55.9)),  # 20
        (-1002.757, d21, None),
        (-71.131, 6.0, (1.84666, 23.8)),
        (-46.818, 14.78, None),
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
