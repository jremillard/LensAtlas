"""US8687283B2/example-5: zoom lens, 13 elements, 5.18 to 67.34 mm, f/3.07 to 6.53. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d24, d26
    1: (5.18, 3.07, 33.66, 0.62, 14.56, 0.83, 4.56, 7.37),
    2: (22.0, 5.03, 8.91, 9.17, 2.95, 12.45, 5.39, 6.53),
    3: (67.34, 6.53, 2.93, 15.51, 0.3, 15.1, 10.23, 1.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.130253, -1.01931e-04, -8.32531e-06, 2.65338e-07, -5.76512e-09),
    15: (-0.453654, -1.16135e-04, -7.49732e-08, -1.33482e-08, 0.0),
    16: (4.34951, 1.13151e-04, 0.0, 0.0, 0.0),
    25: (0.0, -1.02524e-04, -8.0923e-07, -2.07183e-09, 0.0),
}  # fmt: skip


def rows(d5, d14, d22, d24, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.379, 1.1, (1.84666, 23.8)),  # 1
        (19.194, 4.81, (1.497, 81.5)),
        (194.668, 0.1, None),
        (21.494, 2.71, (1.7725, 49.6)),
        (112.144, d5, None),  # 5
        (174.42, 1.05, (1.85135, 40.1)),
        (6.309, 3.59, None),
        (-12.954, 0.6, (1.883, 40.8)),
        (22.255, 0.13, None),
        (17.073, 2.21, (1.94595, 18)),  # 10
        (-24.697, 4.8, None),
        (0.0, 4.9, None),
        (-16.95, 0.6, (1.883, 40.8)),
        (-34.945, d14, None),
        (8.155, 2.7, (1.55332, 71.7)),  # 15
        (-25.294, 1.0, None),
        (0.0, 1.0, None),  # 17: stop
        (11.782, 0.6, (1.84666, 23.8)),
        (6.687, 1.47, None),
        (12.671, 3.4, (1.58144, 40.8)),  # 20
        (-9.938, 0.6, (1.8061, 33.3)),
        (-37.106, d22, None),
        (-66.449, 0.7, (1.7725, 49.6)),
        (12.33, d24, None),
        (10.58, 3.91, (1.48749, 70.2)),  # 25
        (-17.28, d26, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 2.8, None),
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
