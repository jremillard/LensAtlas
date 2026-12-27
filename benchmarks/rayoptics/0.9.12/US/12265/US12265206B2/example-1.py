"""US12265206B2/example-1: zoom lens, 10 elements, 4.92 to 24.12 mm, f/2.1 to 5.3. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d17
    1: (4.92, 2.1, 42.5, 15.65, 0.4),
    2: (14.52, 3.7, None, 2.94, 8.05),
    3: (24.12, 5.3, None, 0.35, 15.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.41581e-04, 3.63957e-07, 5.61312e-08, -1.34655e-10),
    8: (0.0, -4.57301e-04, -2.56965e-05, -1.44572e-06, 1.59999e-08),
    9: (0.0, 7.93148e-05, 1.13199e-06, -2.68201e-06, 1.77107e-07),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-122.971, 1.28, (2.0509, 26.9)),  # 1
        (-28.596, 0.6, (1.88202, 37.2)),
        (11.584, 2.34, None),
        (-35.401, 0.45, (1.497, 81.5)),
        (8.913, 1.95, (2.0509, 26.9)),  # 5
        (22.143, d6, None),
        (0.0, 0.3, None),  # 7: stop
        (10.057, 1.7, (1.6935, 53.2)),
        (18.337, 0.15, None),
        (7.324, 3.59, (1.497, 81.5)),  # 10
        (-6.912, 0.16, None),
        (-25.494, 0.45, (1.92286, 18.9)),
        (32.635, 1.64, None),
        (13.158, 2.74, (1.85478, 24.8)),
        (-401.405, 0.97, None),  # 15
        (-4.552, 0.45, (1.90366, 31.3)),
        (-13.043, d17, None),
        (32.993, 1.08, (1.95906, 17.5)),
        (-118.561, 0.9, None),
        (0.0, 0.5, (1.52, 61.4)),  # 20
        (0.0, 2.12, None),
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
