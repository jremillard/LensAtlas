"""US7961405B2/example-1: zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.88 to 6.06. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (4.43, 2.88, 36.73, 13.24, 3.29, 3.24),
    2: (10.29, 4.09, 20.64, 3.92, 10.18, 3.15),
    3: (20.85, 6.06, 10.53, 0.35, 22.42, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-107.33, 4.04232e-05, 1.9693e-06, -4.86549e-08, 2.57221e-10),
    2: (-2.49863, 1.45353e-03, -1.88947e-05, 6.50736e-07, -1.22778e-08),
    5: (-0.252946, -2.90139e-04, -6.10419e-06, 2.36183e-07, -1.70905e-08),
    14: (-921.809, 4.61945e-04, -3.30079e-05, 1.21214e-06, -1.83285e-08),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-70.635, 1.05, (1.84954, 40.1)),  # 1
        (5.476, 1.81, None),
        (9.457, 1.7, (1.92286, 18.9)),
        (20.952, d4, None),
        (5.724, 1.56, (1.84954, 40.1)),  # 5
        (75.396, 0.2, None),
        (7.154, 1.1, (1.6968, 55.5)),
        (-38.616, 0.4, (1.80518, 25.4)),
        (3.768, 0.81, None),
        (61.821, 0.9, (1.6968, 55.5)),  # 10
        (-16.566, 0.5, None),
        (0.0, 0.0, None),  # 12: stop
        (0.0, d13, None),
        (53.898, 1.7, (1.6935, 53.2)),
        (-19.698, d15, None),  # 15
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.4, None),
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
