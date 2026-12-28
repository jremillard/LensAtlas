"""US8878911B2/embodiment-2: zoom lens, 23 elements, 4.5 to 31.5 mm, f/2.8 to 3.56. RayOptics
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
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d19, d27, d30, d49
    1: (4.5, 2.8, 33.69, 0.98, 23.85, 1.5, 4.946359),
    2: (9.0, 2.8, 18.43, 11.55, 10.81, 3.97, 4.940535),
    3: (13.5, 2.8, 12.53, 16.05, 5.67, 4.61, 4.94025),
    4: (24.75, 2.8, 6.91, 21.09, 2.27, 2.96, 4.944786),
    5: (31.5, 3.56, 5.44, 22.58, 2.64, 1.1, 4.969063),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-25.3962, 6.58841e-06, -4.56899e-09, 8.55051e-13, 7.52786e-15, -9.57386e-18),
    10: (-1672660.0, 2.31183e-06, 3.97576e-10, -1.82432e-12, 1.33069e-14, -4.60575e-17),
}  # fmt: skip


def rows(d19, d27, d30, d49):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.018, 1.5, (1.883, 40.8)),  # 1
        (26.65, 8.97, None),
        (-59.407, 1.3, (1.83481, 42.7)),
        (113.421, 0.15, None),
        (56.295, 4.06, (1.80809, 22.8)),  # 5
        (288.706, 3.0, None),
        (0.0, 5.0, (1.51633, 64.1)),
        (0.0, 36.0, None),
        (37.702, 5.77, (1.60311, 60.6)),
        (-12555.617, 3.0, None),  # 10
        (0.0, 29.0, (1.51633, 64.1)),
        (0.0, 3.0, None),
        (100.852, 1.0, (1.72047, 34.7)),
        (22.997, 4.79, (1.43875, 94.9)),
        (-102.478, 0.15, None),  # 15
        (31.778, 2.75, (1.497, 81.5)),
        (140.216, 0.15, None),
        (27.432, 2.12, (1.60311, 60.6)),
        (47.136, d19, None),
        (26.407, 0.7, (1.883, 40.8)),  # 20
        (8.567, 1.61, None),
        (-25.806, 0.7, (1.816, 46.6)),
        (42.536, 1.11, None),
        (17.239, 2.35, (1.80809, 22.8)),
        (-51.82, 0.66, None),  # 25
        (-16.696, 0.7, (1.7725, 49.6)),
        (-213.834, d27, None),
        (-20.535, 0.7, (1.72916, 54.7)),
        (65.992, 1.63, (1.80809, 22.8)),
        (-161.001, d30, None),  # 30
        (0.0, 1.7, None),  # 31: stop
        (49.265, 3.22, (1.58913, 61.1)),
        (-23.028, 0.15, None),
        (22.746, 0.7, (1.83481, 42.7)),
        (12.401, 3.79, (1.50137, 56.4)),  # 35
        (68.072, 5.64, None),
        (56.101, 4.18, (1.50137, 56.4)),
        (-14.585, 0.7, (1.83481, 42.7)),
        (-169.718, 0.15, None),
        (15.175, 2.94, (1.58913, 61.1)),  # 40
        (52.689, 10.0, None),
        (39.477, 0.7, (1.883, 40.8)),
        (9.519, 3.16, (1.497, 81.5)),
        (-68.987, 0.5, None),
        (43.033, 1.79, (1.50137, 56.4)),  # 45
        (-57.075, 5.0, None),
        (0.0, 21.0, (1.70154, 41.2)),
        (0.0, 6.75, (1.51633, 64.1)),
        (0.0, d49, None),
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
