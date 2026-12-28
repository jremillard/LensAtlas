"""US9219864B2/embodiment-3: zoom lens, 14 elements, 9.5 to 17.52 mm, f/4.64 to 5.55. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d10, d12, d21, d23, d26
    1: (9.5, 4.64, 55.17, 29.73, 1.84, 1.36, 4.71, 38.0),
    2: (14.52, 5.21, 43.26, 10.89, 1.46, 2.28, 4.19, 47.58),
    3: (19.7, 5.8, 34.74, 1.43, 1.1, 3.65, 3.19, 56.42),
    4: (11.59, 4.88, 49.68, 19.99, 1.67, 1.6, 4.64, 42.24),
    5: (17.52, 5.55, 37.95, 4.71, 1.25, 3.08, 3.61, 52.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -8.83418e-06, -2.62348e-09, -6.11182e-11, 1.11613e-13, -1.08535e-16),
    26: (0.0, 8.6932e-06, -5.05138e-08, 2.89866e-09, -5.15025e-11, 3.9515e-13),
}  # fmt: skip


def rows(d10, d12, d21, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.396, 1.7, (1.72916, 54.7)),  # 1
        (31.391, 0.5, None),
        (31.434, 3.0, (1.52996, 55.8)),
        (19.441, 20.0, None),
        (75.91, 1.0, (1.883, 40.8)),  # 5
        (14.489, 8.32, None),
        (-22.575, 1.0, (1.59522, 67.7)),
        (231.982, 0.15, None),
        (64.13, 3.98, (1.72047, 34.7)),
        (-32.388, d10, None),  # 10
        (-64.356, 1.87, (1.48749, 70.2)),
        (-26.659, d12, None),
        (24.225, 0.5, (1.91082, 35.3)),
        (11.816, 3.31, (1.60342, 38)),
        (-165.873, 1.94, None),  # 15
        (0.0, 6.87, None),  # 16: stop
        (-12.779, 0.5, (1.883, 40.8)),
        (14.863, 3.88, (1.64769, 33.8)),
        (-14.534, 0.1, None),
        (23.873, 3.94, (1.43875, 94.9)),  # 20
        (-14.243, d21, None),
        (-184.591, 0.7, (1.91082, 35.3)),
        (56.934, d23, None),
        (54.627, 0.7, (1.91082, 35.3)),
        (15.84, 4.36, (1.55332, 71.7)),  # 25
        (-33.715, d26, None),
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
