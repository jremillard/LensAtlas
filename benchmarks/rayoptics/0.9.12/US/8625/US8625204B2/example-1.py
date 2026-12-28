"""US8625204B2/example-1: zoom lens, 8 elements, 5.12 to 39.01 mm, f/3.33 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (5.12, 3.33, 33.04, 0.3, 19.2, 5.69, 4.37),
    2: (6.6, 3.57, 28.39, 1.68, 14.5, 5.35, 5.68),
    3: (39.01, 6.3, 5.67, 16.35, 0.97, 16.7, 6.93),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 2.11455e-05, 1.11207e-06, -4.97616e-08),
    11: (-1.01603, 7.1163e-04, -2.05335e-05, 1.06051e-06),
    12: (-1042.72, -1.51387e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.145, 0.5, (1.92286, 18.9)),  # 1
        (16.357, 2.1, (1.7725, 49.6)),
        (91.251, d3, None),
        (107.994, 0.3, (1.80604, 40.8)),
        (6.248, 3.11, None),  # 5
        (-24.577, 0.4, (1.7725, 49.6)),
        (37.208, 0.1, None),
        (12.545, 1.37, (1.95906, 17.5)),
        (38.533, d9, None),
        (0.0, -0.4, None),  # 10: stop
        (4.438, 1.56, (1.58313, 59.4)),
        (-61.644, 0.2, None),
        (4.597, 0.4, (1.94595, 18)),
        (3.26, 1.4, None),
        (0.0, d15, None),  # 15
        (17.989, 1.1, (1.51633, 64.1)),
        (-286.294, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.97, None),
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
