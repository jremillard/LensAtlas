"""US8736971B2/example-2: zoom lens, 21 elements, 24.7 to 68.25 mm, f/2.91. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d16, d25, d28, d35
    1: (24.7, 2.91, 41.22, 3.21, 17.09, 0.69, 9.31, 38.42),
    2: (34.91, 2.91, 31.79, 15.77, 9.94, 4.3, 5.71, 42.01),
    3: (68.25, 2.91, 17.59, 40.6, 1.05, 9.08, 0.92, 53.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.30747e-05, -7.43299e-09, -7.41602e-12, 7.77842e-14),
    23: (0.0, -6.87604e-06, 2.24848e-09, -1.10262e-11, 7.00033e-14),
    28: (0.0, -1.07649e-06, 2.92429e-10, -8.1172e-12, 3.01831e-14),
    34: (0.0, -5.49366e-06, -2.75698e-09, -8.44615e-12, -6.02441e-15),
}  # fmt: skip


def rows(d5, d16, d25, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (214.31, 2.0, (1.84666, 23.9)),  # 1
        (85.357, 8.6, (1.7725, 49.6)),
        (334.696, 0.15, None),
        (58.434, 6.96, (1.804, 46.6)),
        (104.363, d5, None),  # 5
        (84.749, 0.05, (1.52421, 51.4)),
        (59.53, 1.5, (1.883, 40.8)),
        (16.668, 8.28, None),
        (-46.739, 1.2, (1.59282, 68.6)),
        (29.584, 3.77, (1.83481, 42.7)),  # 10
        (41.274, 0.23, None),
        (36.615, 4.88, (1.51742, 52.4)),
        (-54.495, 3.07, None),
        (-20.885, 1.2, (1.51742, 52.4)),
        (113.075, 2.54, (1.84666, 23.9)),  # 15
        (-81.636, d16, None),
        (0.0, 0.25, None),  # 17: stop
        (31.551, 3.98, (1.497, 81.5)),
        (146.999, 0.15, None),
        (34.745, 1.6, (1.834, 37.2)),  # 20
        (18.906, 10.75, (1.497, 81.5)),
        (-118.586, 0.15, None),
        (91.061, 6.41, (1.7725, 49.6)),
        (-29.797, 1.5, (1.834, 37.2)),
        (-68.933, d25, None),  # 25
        (-89.645, 3.95, (1.80809, 22.8)),
        (-24.421, 1.2, (1.816, 46.6)),
        (61.98, d28, None),
        (51.86, 6.41, (1.5924, 68.3)),
        (-42.592, 0.15, None),  # 30
        (134.5, 4.86, (1.497, 81.5)),
        (-41.347, 1.5, (1.84666, 23.9)),
        (58.026, 2.31, None),
        (191.875, 2.31, (1.85006, 40.2)),
        (-126.942, d35, None),  # 35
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
