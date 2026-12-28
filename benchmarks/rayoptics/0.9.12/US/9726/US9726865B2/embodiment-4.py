"""US9726865B2/embodiment-4: zoom lens, 16 elements, 36.11 to 79.07 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d24, d29
    1: (36.11, 4.1, 31.9, 4.76, 20.427, 4.552, 5.828, 48.06101),
    2: (51.17, 4.1, 22.9, 15.301, 9.601, 6.691, 2.666, 55.945983),
    3: (79.07, 4.1, 15.0, 43.289, 2.513, 9.23, 2.0, 58.898261),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.024e-06, -1.018e-09, 1.014e-11, -9.418e-15),
    17: (0.0, -5.414e-06, -1.874e-08, 1.547e-10, -6.93e-13),
    25: (0.0, -7.578e-06, 1.095e-08, -7.537e-11, 2.086e-13),
}  # fmt: skip


def rows(d5, d13, d19, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28758.804, 1.96, (1.84666, 23.8)),  # 1
        (146.807, 5.33, (1.741, 52.7)),
        (-2188.728, 0.1, None),
        (66.241, 5.21, (1.816, 46.6)),
        (132.631, d5, None),  # 5
        (125.752, 1.8, (1.72916, 54.7)),
        (19.796, 6.46, None),
        (-88.906, 1.4, (1.834, 37.2)),
        (49.851, 0.1, None),
        (33.761, 7.5, (1.8, 29.9)),  # 10
        (-53.342, 4.31, None),
        (-24.898, 1.74, (1.61272, 58.7)),
        (-75.917, d13, None),
        (0.0, 3.15, None),  # 14: stop
        (51.946, 4.9, (1.603, 65.5)),  # 15
        (-77.894, 0.3, None),
        (71.127, 5.52, (1.52501, 70.4)),
        (-25.145, 1.5, (1.80518, 25.4)),
        (-38.032, d19, None),
        (-36.761, 4.99, (1.72, 50.2)),  # 20
        (-16.613, 1.5, (1.6516, 58.5)),
        (58.421, 3.69, None),
        (-37.199, 2.62, (1.59551, 39.2)),
        (-26.318, d24, None),
        (65.515, 6.84, (1.497, 81.6)),  # 25
        (-41.366, 0.2, None),
        (-558.125, 1.2, (1.59551, 39.2)),
        (28.478, 4.39, (1.497, 81.6)),
        (103.934, d29, None),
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
