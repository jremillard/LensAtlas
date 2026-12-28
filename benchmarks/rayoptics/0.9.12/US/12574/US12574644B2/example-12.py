"""US12574644B2/example-12: zoom lens, 15 elements, 20.61 to 67.9 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d17, d22, d26, d28
    1: (20.61, 4.12, 43.845, 0.8, 20.0, 5.59, 3.37, 10.37, 17.32),
    2: (36.05, 4.12, 30.94, 14.14, 9.32, 2.59, 2.41, 14.33, 26.95),
    3: (67.9, 4.12, 17.65, 33.84, 2.0, 1.0, 2.3, 16.03, 42.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.38159e-06, -2.19323e-07, 9.07387e-10, -3.96897e-12),
    7: (0.0, -9.3436e-06, -2.31682e-07, 6.57539e-10, -2.83771e-12),
    13: (0.0, 2.31312e-05, 1.39769e-07, -3.7323e-10, 1.77318e-12),
    14: (0.0, 3.1353e-05, 1.74534e-07, -3.77148e-10, 2.30157e-12),
    21: (0.0, -3.47161e-05, 1.97142e-08, -5.57216e-10, -5.10292e-13),
    22: (0.0, 3.30726e-05, -5.12963e-08, -8.95613e-11, -2.12878e-12),
    25: (0.0, 1.76298e-05, -1.3847e-07, 4.27292e-10, -1.18477e-12),
    26: (0.0, 1.90553e-05, -9.73622e-08, 5.63201e-10, -2.55699e-12),
}  # fmt: skip


def rows(d3, d11, d17, d22, d26, d28):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.664, 1.7, (1.94595, 18)),  # 1
        (57.456, 7.2, (1.64, 60.2)),
        (640.516, d3, None),
        (157.642, 1.3, (1.7725, 49.6)),
        (14.219, 8.49, None),  # 5
        (-50.958, 1.04, (1.76802, 49.2)),
        (-500.0, 0.2, None),
        (113.244, 3.15, (1.85478, 24.8)),
        (-48.972, 1.56, None),
        (-23.517, 1.0, (1.497, 81.6)),  # 10
        (-71.945, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (33.936, 3.23, (1.76802, 49.2)),
        (58.291, 0.2, None),
        (16.65, 1.0, (1.8707, 40.7)),  # 15
        (12.223, 5.92, (1.48749, 70.4)),
        (33.788, d17, None),
        (27.133, 4.57, (1.497, 81.6)),
        (-46.112, 1.0, (1.8061, 33.3)),
        (59.459, 3.03, None),  # 20
        (27.462, 6.2, (1.4971, 81.6)),
        (-19.811, d22, None),
        (-81.14, 3.1, (1.85478, 24.8)),
        (-32.992, 0.2, None),
        (-40.386, 1.0, (1.76802, 49.2)),  # 25
        (53.043, d26, None),
        (-25.104, 1.0, (1.84666, 23.8)),
        (-33.333, d28, None),
        (0.0, 0.0, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
