"""US11835698B2/example-3: zoom lens, 12 elements, 28.84 to 60 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d18, d20, d24
    1: (28.84, 4.12, 32.68, 51.44, 12.65, 0.99, 15.44, 19.7),
    2: (33.2, 4.12, 31.82, 38.63, 12.07, 1.93, 14.88, 21.65),
    3: (60.0, 4.12, 19.83, 3.1, 6.2, 5.63, 13.06, 35.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.79444e-05, 6.83669e-07, -4.55763e-09, 2.51149e-11, -4.71818e-14),
    22: (0.0, 1.15444e-05, 3.82825e-07, -1.42844e-09, 1.85804e-12, 2.26883e-14),
}  # fmt: skip


def rows(d4, d12, d18, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1261.978, 1.75, (1.83481, 42.7)),  # 1
        (29.403, 8.02, None),
        (33.753, 3.48, (1.92286, 20.9)),
        (47.518, d4, None),
        (435.648, 1.3, (1.84666, 23.8)),  # 5
        (88.348, 2.28, (1.883, 40.8)),
        (-113.328, 0.96, None),
        (44.314, 2.01, (1.7725, 49.6)),
        (193.879, 1.64, None),
        (77.542, 3.32, (1.497, 81.5)),  # 10
        (-42.143, 1.15, (1.744, 44.8)),
        (133.916, d12, None),
        (0.0, 0.76, None),  # 13: stop
        (33.973, 1.15, (1.6398, 34.5)),
        (14.53, 6.17, (1.497, 81.5)),  # 15
        (-405.427, 0.15, None),
        (52.432, 2.78, (2.001, 29.1)),
        (299.093, d18, None),
        (37.718, 0.75, (1.54814, 45.8)),
        (13.807, d20, None),  # 20
        (-27.13, 2.3, (1.5311, 55.9)),
        (-24.677, 0.15, None),
        (0.0, 1.0, (1.51633, 64.1)),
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
