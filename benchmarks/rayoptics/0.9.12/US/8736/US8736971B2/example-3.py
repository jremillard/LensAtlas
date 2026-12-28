"""US8736971B2/example-3: zoom lens, 18 elements, 24.7 to 67.88 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d15, d24, d33
    1: (24.7, 2.91, 41.22, 2.75, 13.76, 8.79, 38.08),
    2: (34.93, 2.91, 31.77, 11.72, 7.73, 4.8, 46.62),
    3: (67.88, 2.91, 17.68, 30.3, 0.23, 0.74, 63.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 7.24687e-06, -9.33789e-09, 2.38226e-11, -5.23831e-14, 8.03521e-17),
    22: (0.0, 5.45182e-06, 4.70739e-09, 2.0643e-13, 7.1617e-14, -2.30646e-17),
    29: (0.0, 2.73159e-05, -1.56554e-07, 4.00484e-10, -7.50876e-13, 7.0143e-16),
    30: (0.0, 4.4299e-05, -1.3391e-07, 3.22402e-10, -4.4014e-13, 2.46872e-16),
}  # fmt: skip


def rows(d5, d15, d24, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (203.844, 2.1, (1.84666, 23.9)),  # 1
        (72.022, 7.41, (1.7725, 49.6)),
        (330.893, 0.15, None),
        (56.152, 6.73, (1.7725, 49.6)),
        (146.214, d5, None),  # 5
        (108.833, 1.6, (1.883, 40.8)),
        (16.535, 7.96, None),
        (-46.335, 1.15, (1.59522, 67.7)),
        (21.502, 4.18, (1.883, 40.8)),
        (66.987, 1.43, None),  # 10
        (126.217, 3.1, (1.5927, 35.3)),
        (-49.936, 1.62, None),
        (-23.459, 1.15, (1.72916, 54.7)),
        (432.841, 2.76, (1.84666, 23.9)),
        (-57.478, d15, None),  # 15
        (0.0, 1.9, None),
        (0.0, 0.0, None),  # 17: stop
        (27.563, 1.45, (1.883, 40.8)),
        (21.272, 11.03, (1.497, 81.5)),
        (-66.483, 0.2, None),  # 20
        (43.019, 2.7, (1.58313, 59.4)),
        (63.198, 4.67, None),
        (-45.003, 1.4, (1.72047, 34.7)),
        (-151.84, d24, None),
        (31.049, 6.94, (1.43875, 94.9)),  # 25
        (-216.866, 0.2, None),
        (47.221, 5.86, (1.497, 81.5)),
        (-71.326, 1.9, None),
        (-208.068, 2.13, (1.85006, 40.2)),
        (86.193, 2.76, None),  # 30
        (-613.677, 1.4, (1.834, 37.2)),
        (57.864, 5.29, (1.51633, 64.1)),
        (-61.669, d33, None),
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
