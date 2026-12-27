"""US12625353B2/example-3: zoom lens, 11 elements, 12.4 to 29.1 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d16, d20
    1: (12.4, 4.1, 47.91, 19.99, 1.66, 2.58),
    2: (18.69, 4.1, None, 10.92, 2.03, 11.29),
    3: (29.1, 4.1, None, 1.84, 5.63, 16.76),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, 2.94393e-04, 7.13003e-07, -1.72892e-08),
    20: (0.0, 3.24911e-04, 1.01599e-06, -1.72183e-08),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.706, 1.0, (1.7725, 49.6)),  # 1
        (14.414, 5.2, None),
        (-441.444, 1.0, (1.59282, 68.6)),
        (16.131, 3.3, None),
        (21.292, 3.27, (1.84666, 23.8)),  # 5
        (38.733, d6, None),
        (-260.84, 2.46, (1.48749, 70.2)),
        (-33.213, 2.0, None),
        (0.0, 2.0, None),  # 9: stop
        (20.926, 4.64, (1.8515, 40.8)),  # 10
        (-18.671, 0.22, None),
        (-17.428, 0.8, (1.85478, 24.8)),
        (218.347, 4.07, None),
        (28.492, 1.0, (1.72916, 54.7)),
        (9.356, 5.18, (1.497, 81.5)),  # 15
        (-24.952, d16, None),
        (-22.72, 0.8, (1.57099, 50.8)),
        (148.402, 1.72, None),
        (-23.196, 2.0, (1.5311, 55.9)),
        (-30.564, d20, None),  # 20
        (-120.0, 4.34, (1.7725, 49.6)),
        (-27.692, 12.79, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
