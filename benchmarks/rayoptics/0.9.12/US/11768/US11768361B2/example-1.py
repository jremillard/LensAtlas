"""US11768361B2/example-1: zoom lens, 21 elements, 24.3 to 294.97 mm, f/4.12 to 6.49. RayOptics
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
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d12, d24, d29, d32, d36
    1: (24.3, 4.12, 37.76, 0.99, 25.32, 10.75, 12.19, 9.0, 12.23),
    2: (85.03, 5.4, 14.28, 33.28, 11.82, 4.24, 7.0, 14.19, 47.13),
    3: (294.97, 6.49, 4.19, 72.72, 2.35, 1.0, 1.5, 19.69, 64.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -3.15382e-06, 8.92401e-08, -2.62557e-10, 2.43136e-12, 1.92085e-15),
    26: (0.0, 1.94447e-05, 8.00656e-08, -7.14666e-11, 9.56772e-13, 8.59893e-15),
}  # fmt: skip


def rows(d5, d12, d24, d29, d32, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.147, 2.4, (1.90366, 31.3)),  # 1
        (71.272, 8.23, (1.497, 81.5)),
        (-7459.449, 0.15, None),
        (82.892, 6.55, (1.497, 81.5)),
        (1699.73, d5, None),  # 5
        (-25607.668, 1.75, (1.8515, 40.8)),
        (24.93, 4.73, None),
        (-161.592, 1.4, (1.53775, 74.7)),
        (24.23, 3.97, (1.89286, 20.4)),
        (99.056, 2.16, None),  # 10
        (-53.039, 1.2, (1.76385, 48.5)),
        (-1213.107, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (32.991, 3.12, (1.57501, 41.5)),
        (-122.831, 0.2, None),  # 15
        (36.54, 3.6, (1.61293, 37)),
        (-48.962, 1.0, (1.95375, 32.3)),
        (45.085, 1.09, None),
        (49.738, 1.0, (1.95375, 32.3)),
        (22.552, 3.8, (1.71999, 50.2)),  # 20
        (-82.995, 2.11, None),
        (-25.563, 2.91, (1.95375, 32.3)),
        (-14.773, 1.0, (1.834, 37.2)),
        (-118.315, d24, None),
        (60.756, 4.29, (1.58313, 59.4)),  # 25
        (-39.177, 1.52, None),
        (29373.826, 1.3, (1.85478, 24.8)),
        (74.143, 9.06, (1.497, 81.5)),
        (-26.28, d29, None),
        (77.159, 2.67, (2.00069, 25.5)),  # 30
        (-495.414, 1.35, (1.8919, 37.1)),
        (29.373, d32, None),
        (-35.391, 1.5, (1.8919, 37.1)),
        (-357.011, 0.15, None),
        (229.921, 3.11, (1.89286, 20.4)),  # 35
        (-87.477, d36, None),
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
