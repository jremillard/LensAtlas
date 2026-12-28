"""US8264780B2/table-21: zoom lens, 11 elements, 3.62 to 35 mm, f/3.2 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d22, d26
    1: (3.62, 3.2, 43.4, 0.34, 8.446, 3.764, 1.961, 0.590272),
    2: (13.0, 4.6, 12.4, 8.655, 3.414, 7.229, 3.622, 0.591311),
    3: (35.0, 4.5, 4.6, 15.168, 1.0, 8.346, 1.714, 0.58741),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.986e-04, -1.292e-04, 2.085e-05, -6.747e-06),
    12: (0.0, -1.518e-03, 1.051e-04, -6.093e-05, 0.0),
    14: (-1.0, -5.127e-04, 1.721e-04, -1.848e-05, 0.0),
    15: (0.0, 2.027e-04, 4.308e-05, -1.203e-05, 0.0),
    21: (0.0, -9.038e-04, -1.318e-04, 1.302e-06, 0.0),
    22: (0.0, -1.126e-03, -2.269e-04, 6.45e-06, -6.082e-08),
}  # fmt: skip


def rows(d6, d12, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.553, 0.65, (1.90366, 31.3)),  # 1
        (14.535, 0.218, None),
        (16.021, 1.847, (1.497, 81.6)),
        (112.7, 0.07, None),
        (15.654, 2.012, (1.59282, 68.6)),  # 5
        (-329.969, d6, None),
        (-94.994, 0.58, (1.883, 40.8)),
        (3.482, 1.345, None),
        (18.025, 0.5, (1.7725, 49.6)),
        (5.288, 0.072, None),  # 10
        (5.349, 0.94, (2.00178, 19.3)),
        (14.448, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (6.367, 1.0, (1.58989, 66.8)),
        (-29.985, 0.072, None),  # 15
        (4.266, 1.52, (1.48749, 70.4)),
        (-3.567, 0.5, (1.834, 37.3)),
        (-6.677, 0.07, None),
        (5.292, 0.5, (1.90366, 31.3)),
        (2.635, d20, None),  # 20
        (9.613, 1.1, (1.54358, 55.7)),
        (46.13, d22, None),
        (0.0, 0.35, (1.5168, 64.2)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 25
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
