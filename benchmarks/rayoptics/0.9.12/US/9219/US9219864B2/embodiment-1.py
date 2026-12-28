"""US9219864B2/embodiment-1: zoom lens, 14 elements, 10.3 to 17.46 mm, f/4.64 to 5.71. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d10, d21, d23, d26
    1: (10.3, 4.64, 52.98, 18.12, 1.25, 3.8, 35.35),
    2: (13.96, 5.19, 44.37, 7.58, 1.57, 3.48, 42.66),
    3: (17.46, 5.71, 38.04, 1.64, 1.9, 3.15, 49.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -3.84236e-05, -7.6339e-08, -6.26237e-10, 3.48984e-12, -1.12759e-14),
    26: (0.0, 1.25041e-05, -1.14292e-07, 4.98491e-09, -1.03089e-10, 7.40509e-13),
}  # fmt: skip


def rows(d10, d21, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.999, 1.2, (1.7725, 49.6)),  # 1
        (18.939, 0.21, None),
        (18.794, 3.0, (1.52996, 55.8)),
        (12.302, 13.97, None),
        (27.078, 0.85, (1.7725, 49.6)),  # 5
        (11.734, 5.86, None),
        (-18.556, 0.86, (1.59522, 67.7)),
        (-193.388, 0.15, None),
        (43.637, 3.35, (1.72047, 34.7)),
        (-36.162, d10, None),  # 10
        (-51.134, 1.22, (1.48749, 70.2)),
        (-31.161, 1.29, None),
        (24.67, 0.8, (1.91082, 35.3)),
        (10.275, 2.98, (1.60342, 38)),
        (-52.144, 2.17, None),  # 15
        (0.0, 4.04, None),  # 16: stop
        (-69.148, 0.8, (1.83481, 42.7)),
        (10.223, 3.33, (1.64769, 33.8)),
        (-84.53, 0.15, None),
        (16.445, 4.22, (1.497, 81.5)),  # 20
        (-16.445, d21, None),
        (-43.861, 0.7, (1.91082, 35.3)),
        (54.842, d23, None),
        (83.184, 0.8, (1.91082, 35.3)),
        (12.879, 7.14, (1.58313, 59.4)),  # 25
        (-19.588, d26, None),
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
