"""US8873158B2/embodiment-1: zoom lens, 7 elements, 5.11 to 24.25 mm, f/2.88 to 6.09. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (5.11, 2.88, 37.74, 15.76, 4.97, 3.0),
    2: (12.76, 4.88, 17.23, 4.17, 13.45, 3.0),
    3: (24.25, 6.09, 9.13, 0.5, 26.17, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-38.7519, 1.00832e-05, 2.705e-06, -5.94864e-08, 2.56058e-10, 1.734e-12),
    2: (-1.39145, 3.56819e-04, 7.55304e-06, -1.4304e-07, 2.05905e-09, -4.52444e-11),
    5: (-0.227089, -3.07024e-04, -6.29064e-06, 2.04588e-07, -2.35144e-08, 0.0),
    10: (487.266, 4.43585e-04, 3.53534e-05, -7.59402e-06, 5.32148e-07, 0.0),
    11: (0.0, 0.0, 0.0, -6.73754e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-70.07, 1.0, (1.84954, 40.1)),  # 1
        (6.688, 1.91, None),
        (10.503, 1.53, (1.94595, 18)),
        (20.495, d4, None),
        (6.82, 1.6, (1.85135, 40.1)),  # 5
        (222.233, 0.2, None),
        (8.056, 1.25, (1.804, 46.6)),
        (44.556, 0.5, (1.80809, 22.8)),
        (3.925, 0.95, None),
        (317.377, 1.3, (1.76802, 49.2)),  # 10
        (-18.077, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (32.356, 1.5, (1.713, 53.9)),
        (-30.223, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 15
        (0.0, 0.41, None),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
