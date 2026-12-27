"""US12809138B2/example-1: zoom lens, 12 elements, 12.42 to 29.07 mm, f/4.1 to 6.4. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d17, d21
    1: (12.42, 4.1, 47.72, 18.7, 1.69, 3.2),
    2: (18.65, 5.13, None, 10.05, 2.74, 10.8),
    3: (29.07, 6.4, None, 1.39, 6.86, 15.34),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, 3.64281e-04, 2.03779e-06, -1.61378e-08),
    21: (0.0, 3.50063e-04, 1.61923e-06, -1.64849e-08),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.51, 1.0, (1.804, 46.5)),  # 1
        (13.253, 5.81, None),
        (384.169, 1.0, (1.59282, 68.6)),
        (16.237, 2.57, None),
        (20.027, 2.35, (1.85478, 24.8)),  # 5
        (43.038, 2.86, None),
        (-122.389, 1.0, (1.497, 81.5)),
        (153.848, d8, None),
        (-132.462, 2.51, (1.48749, 70.2)),
        (-22.094, 2.5, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (16.955, 4.23, (1.83481, 42.7)),
        (-15.911, 1.9, (1.90366, 31.3)),
        (46.587, 4.62, None),
        (20.752, 0.9, (1.804, 46.5)),  # 15
        (8.522, 3.98, (1.497, 81.5)),
        (-23.714, d17, None),
        (-19.766, 0.8, (1.56732, 42.8)),
        (209.263, 2.07, None),
        (-13.721, 2.0, (1.5311, 55.9)),  # 20
        (-19.057, d21, None),
        (-129.61, 4.47, (1.8515, 40.8)),
        (-26.924, 12.29, None),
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
