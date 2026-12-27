"""US8004585B2/embodiment-17: zoom lens, 12 elements, 12.37 to 58.2 mm, f/3.57 to 5.79. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d17, d23
    1: (12.37, 3.56995, 43.108, 0.8, 17.1604, 2.2642, 7.7415, 14.249049),
    2: (26.8312, 4.89113, None, 12.4979, 5.9161, 6.027, 1.9449, 30.0186),
    3: (58.2002, 5.78961, None, 29.9184, 1.2471, 3.8046, 0.9247, 42.804471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.14451e-05, -9.67896e-08, -3.12143e-09, 0.0, 0.0),
    12: (0.0, -8.09473e-05, 2.35817e-06, -5.50379e-08, 0.0, 0.0),
    13: (0.0, -5.63697e-05, 2.26951e-06, -5.35582e-08, 0.0, 0.0),
    20: (0.0, -6.16776e-05, -5.26771e-07, -8.63502e-09, 3.94452e-10, -3.94169e-12),
}  # fmt: skip


def rows(d5, d11, d13, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.1837, 1.2, (1.84666, 23.8)),  # 1
        (47.929, 4.3114, (1.62299, 58.1)),
        (270.7651, 0.1, None),
        (55.4698, 2.96, (1.8042, 46.5)),
        (152.0196, d5, None),  # 5
        (35.0, 0.7, (1.90366, 31.3)),
        (9.5905, 6.1068, None),
        (-18.7605, 1.1, (1.68966, 53)),
        (27.2068, 0.2045, None),
        (21.958, 2.1035, (1.94595, 18)),  # 10
        (518.2829, d11, None),
        (57.663, 1.5588, (1.66547, 55.2)),
        (-25.8397, d13, None),
        (0.0, 0.8, None),  # 14: stop
        (12.3208, 4.5, (1.48749, 70.4)),  # 15
        (53.3447, 2.9411, (1.84666, 23.8)),
        (14.9093, d17, None),
        (19.5117, 5.0, (1.48749, 70.4)),
        (-23.8423, 0.9684, None),
        (-34.7041, 1.1, (1.84666, 23.8)),  # 20
        (23.2197, 2.1941, None),
        (27.0865, 4.4398, (1.7552, 27.5)),
        (-40.2711, d23, None),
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
