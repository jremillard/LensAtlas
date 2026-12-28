"""US9429767B2/table-26: zoom lens, 9 elements, 4.81 to 11.4 mm, f/2.44 to 3.93. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18, d24
    1: (4.81, 2.44, 38.32, 9.184, 1.0, 2.0, 0.374115),
    2: (8.2, 3.31, 24.69, 4.577, 2.123, 5.485, 0.371015),
    3: (11.4, 3.93, 18.28, 1.965, 4.295, 5.924, 0.369762),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.46163e-04, 5.99875e-06, -7.07285e-08),
    2: (0.0, -2.70938e-04, -6.26339e-08, 2.12433e-08),
    10: (0.0, -5.21061e-04, -4.32213e-06, -1.20903e-07),
    11: (0.0, 5.99071e-04, -5.99544e-06, 2.12931e-07),
    19: (0.0, 5.08712e-04, -2.32495e-05, 6.10136e-07),
    20: (0.0, 5.26876e-04, -2.56073e-05, 5.83607e-07),
}  # fmt: skip


def rows(d8, d16, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.111, 0.5, (1.59201, 67)),  # 1
        (5.388, 1.887, None),
        (0.0, 6.591, (1.83481, 42.7)),
        (0.0, 0.58, None),
        (-11.939, 0.5, (1.48749, 70.4)),  # 5
        (9.54, 0.133, None),
        (10.29, 1.067, (2.001, 29.1)),
        (28.484, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.817, 2.355, (1.55332, 71.7)),  # 10
        (-10.787, 0.1, None),
        (9.336, 1.763, (1.59282, 68.6)),
        (-8.353, 0.8, (1.83481, 42.7)),
        (4.298, 0.385, None),
        (5.089, 2.527, (1.437, 95.1)),  # 15
        (-8.547, d16, None),
        (-13.301, 0.55, (1.437, 95.1)),
        (8.595, d18, None),
        (15.689, 1.703, (1.54358, 55.7)),
        (-20.32, 0.358, None),  # 20
        (0.0, 5.731, (1.618, 63.4)),
        (0.0, 0.2, None),
        (0.0, 0.21, (1.5168, 64.2)),
        (0.0, d24, None),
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
