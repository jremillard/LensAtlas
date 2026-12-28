"""US9494775B2/example-5: zoom lens, 14 elements, 12.84 to 60.62 mm, f/2.06 to 4.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d21, d25, d27
    1: (12.84, 2.06, 35.53, 0.96, 23.06, 2.25, 1.67, 4.37, 3.06),
    2: (22.86, 3.5, 24.59, 6.59, 11.02, 2.34, 3.29, 4.44, 8.42),
    3: (60.62, 4.02, 10.51, 18.45, 0.43, 1.34, 9.82, 12.37, 8.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.0780525, -1.88569e-05, 2.09651e-08, 0.0),
    12: (0.0, 7.95782e-07, 4.55832e-08, 0.0),
    17: (0.0, 1.85119e-05, 5.10787e-07, 8.31057e-09),
    18: (0.0, 5.86535e-05, 7.68295e-07, 1.04881e-08),
    24: (0.0, 3.65015e-05, 1.92219e-06, -2.2173e-08),
    25: (0.0, 3.66014e-05, 1.05756e-06, -1.38498e-08),
}  # fmt: skip


def rows(d3, d9, d16, d21, d25, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.064, 1.1, (1.92286, 18.9)),  # 1
        (29.007, 5.54, (1.7725, 49.6)),
        (302.701, d3, None),
        (2065.777, 0.75, (1.91082, 35.3)),
        (12.734, 6.03, None),  # 5
        (-29.048, 0.62, (1.713, 53.9)),
        (61.331, 0.06, None),
        (37.169, 2.16, (1.95906, 17.5)),
        (-193.107, d9, None),
        (0.0, -0.1, None),  # 10
        (19.443, 3.38, (1.76802, 49.2)),
        (-92.597, 0.1, None),
        (12.045, 3.15, (1.48749, 70.2)),
        (21.258, 0.55, (2.00069, 25.5)),
        (11.484, 4.29, None),  # 15
        (0.0, d16, None),  # 16: stop
        (21.182, 1.93, (1.6935, 53.2)),
        (1853.191, 0.81, None),
        (-30.616, 0.65, (1.80518, 25.4)),
        (160.165, 3.05, (1.48749, 70.2)),  # 20
        (-15.148, d21, None),
        (66.752, 1.41, (1.834, 37.2)),
        (192.302, 1.76, None),
        (-14.629, 0.7, (1.85135, 40.1)),
        (-99.212, d25, None),  # 25
        (37.77, 3.67, (1.91082, 35.3)),
        (-280.579, d27, None),
        (0.0, 1.03, (1.51633, 64.1)),
        (0.0, 3.66, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
