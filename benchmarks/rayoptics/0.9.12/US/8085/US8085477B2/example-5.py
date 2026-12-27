"""US8085477B2/example-5: zoom lens, 7 elements, 5.016 to 14.094 mm, f/2.84 to 5.17. RayOptics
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
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d15
    1: (5.01624, 2.8438, 32.5, 8.22258, 2.60434, 2.17407, 0.38444),
    2: (8.40472, 3.7587, None, 3.78587, 5.76071, 1.81161, 0.38807),
    3: (14.0942, 5.1698, None, 0.8, 10.16598, 1.689, 0.39522),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.7964, 4.9527e-04, -1.2914e-05, 2.0317e-07),
    3: (-2.1642, 3.5782e-04, 3.4794e-06, -3.6399e-08),
    5: (-0.1501, -5.4199e-03, -1.9877e-04, -2.6909e-04),
    6: (0.3537, -3.7764e-03, -3.1581e-04, -1.7462e-04),
    11: (3.0398, 2.8242e-03, -2.6491e-04, 2.1346e-05),
    12: (0.0, 7.5456e-03, -1.7255e-03, 8.6189e-05),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-8.7248, 0.51, (1.58313, 59.38)),  # 1
        (11.5405, 0.7, (2.10223, 16.77)),
        (19.0, d3, None),
        (0.0, -0.2, None),  # 4: stop
        (5.5575, 1.25, (1.76802, 49.24)),  # 5
        (-8.8354, 0.2, None),
        (6.833, 0.9, (1.883, 40.76)),
        (100.0, 0.4, (1.84666, 23.78)),
        (2.8989, d9, None),
        (-116.1817, 1.7, (1.81474, 37.03)),  # 10
        (-7.2698, d11, None),
        (-8.5, 0.5, (1.52542, 55.78)),
        (-25.0, 0.2, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, d15, None),  # 15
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
