"""US9274325B2/example-9: zoom lens, 17 elements, 55 to 245 mm, f/4.5 to 6.45. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d26, d29
    1: (55.0, 4.5, 13.95, 1.17, 16.6, 3.96, 16.03, 18.0),
    2: (134.0, 5.29, 5.82, 41.84, 4.99, 7.23, 17.73, 21.16),
    3: (245.0, 6.45, 3.19, 55.87, 0.88, 2.1, 22.53, 39.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 2.04336e-06, 4.24691e-09, 4.27758e-12, 0.0, 0.0),
    17: (0.0, -7.77587e-05, 3.76104e-07, 6.7524e-09, 3.55612e-11, -4.05035e-13),
    18: (0.0, -4.21165e-07, 5.40618e-07, 8.15067e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d26, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.432, 3.06, (1.497, 81.5)),  # 1
        (168.04, 0.2, None),
        (78.052, 1.5, (1.83481, 42.7)),
        (43.199, 6.58, (1.497, 81.5)),
        (-361.938, d5, None),  # 5
        (-193.489, 0.9, (1.804, 46.6)),
        (19.964, 2.7, (1.92286, 18.9)),
        (40.752, 2.26, None),
        (-30.12, 0.9, (1.883, 40.8)),
        (-129.085, d10, None),  # 10
        (26.148, 2.81, (1.73077, 40.5)),
        (-1721.11, 7.13, None),
        (16.672, 5.0, (1.497, 81.5)),
        (-40.477, 0.9, (1.84666, 23.9)),
        (34.745, 2.9, None),  # 15
        (0.0, 3.1, None),  # 16: stop
        (61.848, 1.62, (1.58313, 59.4)),
        (-90.7, 3.5, None),
        (-57.844, 1.81, (1.8061, 33.3)),
        (-17.841, 0.6, (1.6935, 53.2)),  # 20
        (34.829, 5.14, None),
        (25.894, 2.65, (1.48749, 70.2)),
        (-24.704, d23, None),
        (195.568, 0.6, (1.59522, 67.7)),
        (16.216, 1.13, (1.8, 29.8)),  # 25
        (18.168, d26, None),
        (-39.688, 3.08, (1.70154, 41.2)),
        (-14.057, 1.0, (1.59522, 67.7)),
        (-69.193, d29, None),
        (0.0, 1.7, (1.51633, 64.1)),  # 30
        (0.0, 1.45, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
