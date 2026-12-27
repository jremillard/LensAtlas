"""US12265206B2/example-4: zoom lens, 11 elements, 4.6 to 20.7 mm, f/2.15 to 4.75. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d21
    1: (4.6, 2.15, 49.7, 13.96, 2.76),
    2: (12.65, 3.44, None, 2.82, 9.59),
    3: (20.7, 4.75, None, 0.35, 16.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.11134e-04, 1.26081e-06, -1.14637e-08, 1.38765e-09),
    10: (0.0, -4.4134e-04, -1.37936e-05, -1.78258e-06, -1.74217e-10),
    11: (0.0, 7.93148e-05, 2.65801e-06, -2.77408e-06, 7.50166e-08),
}  # fmt: skip


def rows(d8, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.715, 0.7, (2.0509, 26.9)),  # 1
        (13.857, 0.3, None),
        (16.039, 0.5, (1.90043, 37.4)),
        (10.215, 1.45, (1.8061, 40.7)),
        (18.501, 2.6, None),  # 5
        (-9.702, 0.45, (1.497, 81.5)),
        (13.449, 1.42, (1.95906, 17.5)),
        (54.21, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (9.414, 1.7, (1.55332, 71.7)),  # 10
        (41.607, 0.15, None),
        (8.424, 3.56, (1.497, 81.5)),
        (-8.698, 0.32, None),
        (-26.122, 0.45, (1.95906, 17.5)),
        (59.765, 2.15, None),  # 15
        (16.616, 2.57, (1.8, 29.8)),
        (-37.428, 0.91, None),
        (-5.269, 0.45, (1.90366, 31.3)),
        (-12.264, 0.4, None),
        (24.204, 0.95, (1.95906, 17.5)),  # 20
        (32.823, d21, None),
        (0.0, 0.5, (1.52, 61.4)),
        (0.0, 0.45, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
