"""US8670184B2/table-13: zoom lens, 5 elements, 4.7 to 27.2 mm, f/3.6 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (4.7, 3.6, 39.6, 19.413, 3.063, 3.894, 0.5894),
    2: (11.99, 5.8, 18.0, 5.425, 11.621, 3.771, 0.584163),
    3: (27.2, 6.6, 8.6, 0.67, 28.999, 2.35, 0.589307),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.857e-04, -1.785e-05, 1.337e-07, 0.0),
    2: (0.0, 1.245e-05, 4.332e-05, -2.496e-06, 2.846e-08),
    3: (0.0, -8.584e-04, 5.265e-05, -2.358e-06, 3.757e-08),
    4: (0.0, -5.578e-04, 2.103e-05, -1.279e-06, 2.561e-08),
    6: (-3.086, 2.039e-03, 4.064e-06, -6.349e-06, 0.0),
    7: (0.0, 2.608e-03, -2.719e-04, 6.875e-06, 0.0),
    8: (0.0, -3.757e-04, -1.586e-05, -2.524e-05, 1.921e-06),
    9: (0.0, -4.773e-03, 5.929e-04, -1.468e-04, 8.453e-06),
    10: (0.0, 7e-04, -2.357e-05, 9.282e-07, 2.171e-09),
    11: (0.0, 9.883e-04, -4.392e-05, 1.502e-06, 1.053e-09),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-40.448, 0.65, (1.76802, 49.2)),  # 1
        (6.825, 1.66, None),
        (10.108, 2.18, (1.63548, 23.9)),
        (43.316, d4, None),
        (0.0, 0.55, None),  # 5: stop
        (5.221, 2.25, (1.4971, 81.6)),
        (-10.653, 0.05, None),
        (6.94, 1.83, (1.63548, 23.9)),
        (3.14, d9, None),
        (24.0, 1.9, (1.54358, 55.7)),  # 10
        (-23.407, d11, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d15, None),  # 15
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
