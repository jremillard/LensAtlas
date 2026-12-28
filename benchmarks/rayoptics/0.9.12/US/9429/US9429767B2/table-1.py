"""US9429767B2/table-1: zoom lens, 10 elements, 4.15 to 19.5 mm, f/2.48 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d26
    1: (4.15, 2.48, 36.95, 13.682, 1.598, 1.5, 0.373121),
    2: (8.96, 3.96, 19.03, 6.762, 1.989, 8.03, 0.376392),
    3: (19.5, 5.85, 8.91, 0.4, 10.259, 6.122, 0.392669),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -5.91655e-04, 4.19242e-05, -9.44752e-07),
    2: (-0.7783, 1.59951e-04, 3.21429e-05, 4.33866e-06),
    7: (0.0, 1.49614e-03, -6.16539e-06, 1.72731e-06),
    8: (0.0, 9.64306e-04, -2.03742e-05, 1.21174e-06),
    10: (-1.6707, 6.76523e-04, -1.18495e-07, 0.0),
    11: (0.0, 6.45073e-04, -8.98571e-06, 0.0),
    19: (0.0, -1.68757e-04, -1.5403e-04, -2.92815e-06),
    20: (0.0, 2.10232e-04, -1.12353e-04, -4.61782e-06),
    21: (0.0, -2.13837e-04, 0.0, 0.0),
    22: (0.0, -7.27547e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-187.912, 0.4, (1.4971, 81.6)),  # 1
        (4.834, 1.676, None),
        (0.0, 4.0, (1.91082, 35.3)),
        (0.0, 0.093, None),
        (-100.0, 0.967, (1.94594, 18)),  # 5
        (-19.84, 0.347, None),
        (-7.535, 0.6, (1.72903, 54)),
        (-18.248, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.626, 1.67, (1.59201, 67)),  # 10
        (-16.413, 0.1, None),
        (9.186, 1.349, (1.497, 81.6)),
        (-22.807, 0.904, (1.91082, 35.3)),
        (5.366, 0.574, None),
        (12.436, 1.307, (1.59349, 67)),  # 15
        (-9.816, d16, None),
        (-10.999, 0.649, (1.92286, 20.9)),
        (-7.194, 0.83, None),
        (-8.649, 0.5, (1.8208, 42.7)),
        (22.527, d20, None),  # 20
        (44.965, 1.462, (1.54358, 55.7)),
        (-10.407, 0.41, None),
        (0.0, 4.6, (1.6968, 55.5)),
        (0.0, 0.2, None),
        (0.0, 0.21, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
