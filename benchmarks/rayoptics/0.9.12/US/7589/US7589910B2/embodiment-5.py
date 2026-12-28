"""US7589910B2/embodiment-5: zoom lens, 9 elements, 5.24 to 13.1 mm, f/2.9 to 4.2. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18; F/4 is assumed, no result depends on it
    1: (5.24, 2.9, 43.05, 22.434, 6.76, 0.599981),
    2: (8.13, 4.0, None, 10.222, 9.309, 0.599982),
    3: (13.1, 4.2, 19.72, 1.816, 13.696, 0.599725),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0, -1.05887e-04, -2.3493e-06, 8.58632e-09, -8.29139e-11, -4.17598e-12, 1.45126e-14, 9.40862e-16, -1.2338e-17),
    6: (0.0, -2.66404e-05, 2.51497e-07, -1.81549e-08, 9.02091e-11, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -8.70033e-05, 4.18211e-07, -1.17839e-07, 4.35044e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 2.47518e-04, 4.61017e-06, -2.17379e-06, 1.54197e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.994, 1.6, (1.7331, 48.89)),  # 1
        (9.233, 3.01, None),
        (54.196, 0.9, (1.7725, 49.6)),
        (8.75, 3.6, None),
        (16.669, 2.89, (1.71736, 29.52)),  # 5
        (250.0, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (8.038, 1.57, (1.79952, 42.22)),
        (35.515, 0.1, None),
        (10.515, 1.56, (1.7725, 49.6)),  # 10
        (-13.804, 0.96, (1.834, 37.16)),
        (4.277, 3.53, (1.497, 81.54)),
        (8.0, 0.25, None),
        (7.23, 0.5, (1.734, 51.47)),
        (4.239, 3.4, (1.43875, 94.94)),  # 15
        (-19.927, d16, None),
        (0.0, 1.24, (1.5168, 64.2)),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
