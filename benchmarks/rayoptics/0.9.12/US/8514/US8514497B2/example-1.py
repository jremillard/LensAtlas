"""US8514497B2/example-1: zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.88 to 6.18. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (4.43, 2.88, 41.17, 13.23, 3.32, 2.63, 0.988661),
    2: (12.57, 4.53, 17.13, 2.75, 12.88, 2.49, 0.967505),
    3: (20.85, 6.18, 10.53, 0.48, 22.44, 2.35, 0.943375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.35727e-06, 1.47334e-06, -1.42102e-08, 0.0),
    2: (-2.429, 1.32442e-03, -1.7304e-05, 4.97598e-07, -5.2631e-09),
    5: (-0.255852, -3.19809e-04, -7.69713e-06, 5.94453e-07, -5.01903e-08),
    13: (-831.012, 4.71327e-04, -3.30079e-05, 1.21214e-06, -1.84005e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-481.789, 1.05, (1.91082, 35.3)),  # 1
        (5.55, 1.82, None),
        (9.397, 1.52, (2.10225, 16.8)),
        (16.651, d4, None),
        (5.797, 1.56, (1.84954, 40.1)),  # 5
        (117.422, 0.2, None),
        (7.626, 1.1, (1.6968, 55.5)),
        (-27.267, 0.4, (1.80518, 25.4)),
        (3.934, 0.86, None),
        (974.786, 0.9, (1.6968, 55.5)),  # 10
        (-13.197, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (51.173, 1.7, (1.6935, 53.2)),
        (-20.163, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 15
        (0.0, d16, None),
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
