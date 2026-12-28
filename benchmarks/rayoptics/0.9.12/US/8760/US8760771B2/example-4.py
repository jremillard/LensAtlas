"""US8760771B2/example-4: zoom lens, 17 elements, 18.6 to 103.95 mm, f/3.6 to 5.88. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17, d31
    1: (18.6, 3.6, 36.29, 0.9, 31.63, 3.12, 5.45, 35.642119),
    2: (50.0, 5.09, 15.28, 24.0, 7.05, 4.63, 3.94, 56.344158),
    3: (103.95, 5.88, 7.49, 48.93, 1.5, 7.52, 1.05, 67.19968),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    31: (0.0, 2.99992e-05, -4.29579e-08, 2.4214e-09, -2.39016e-11, -6.58966e-14),
}  # fmt: skip


def rows(d6, d13, d15, d17, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.5, None),  # 1
        (127.922, 2.0, (1.84666, 23.8)),
        (76.612, 6.62, (1.497, 81.5)),
        (1483.135, 0.15, None),
        (66.859, 5.86, (1.60738, 56.8)),  # 5
        (325.08, d6, None),
        (79.3, 1.45, (1.91082, 35.3)),
        (15.595, 8.1, None),
        (-84.291, 1.2, (1.83481, 42.7)),
        (42.66, 1.31, None),  # 10
        (30.665, 6.6, (1.84666, 23.8)),
        (-61.686, 1.1, (1.7725, 49.6)),
        (413.544, d13, None),
        (55.003, 1.64, (1.80518, 25.4)),
        (1371.106, d15, None),  # 15
        (-38.056, 0.7, (1.90366, 31.3)),
        (-408.051, d17, None),
        (23.61, 3.66, (1.60311, 60.6)),
        (-91.277, 1.17, None),
        (0.0, 2.0, None),  # 20: stop
        (26.328, 5.54, (1.60311, 60.6)),
        (-23.088, 0.75, (1.8, 29.8)),
        (-67.471, 0.99, None),
        (-65.002, 0.7, (1.7495, 35.3)),
        (15.384, 1.91, (1.7725, 49.6)),  # 25
        (22.891, 1.68, None),
        (335.732, 3.52, (1.6668, 33)),
        (-9.868, 0.8, (1.72047, 34.7)),
        (630.852, 0.15, None),
        (27.288, 2.71, (1.854, 40.4)),  # 30
        (110.032, d31, None),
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
