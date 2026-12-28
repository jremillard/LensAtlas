"""US8854504B2/example-2: zoom lens, 9 elements, 18.54 to 53.93 mm, f/3.58 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d8, d12, d14, d18
    1: (18.54, 3.58, 36.38, 22.96, 6.0, 4.54, 12.05, 18.99),
    2: (30.52, 4.3, 24.11, 9.92, 5.6, 8.47, 8.11, 29.45),
    3: (53.93, 5.88, 14.21, 1.37, 6.13, 14.43, 2.15, 48.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.47179e-05, -2.29373e-08, -1.09333e-11, 0.0),
    14: (0.0, 1.00286e-06, 6.22186e-08, -1.60037e-10, 0.0),
    16: (0.0, 4.18277e-05, 1.87229e-07, -1.01269e-09, 9.38284e-12),
}  # fmt: skip


def rows(d6, d8, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.527, 1.3, (1.8, 29.8)),  # 1
        (13.443, 5.86, None),
        (-79.22, 1.1, (1.816, 46.6)),
        (31.267, 0.1, None),
        (23.219, 2.5, (1.94595, 18)),  # 5
        (73.83, d6, None),
        (32.036, 1.73, (1.58313, 59.4)),
        (620.065, d8, None),
        (21.62, 0.8, (1.84666, 23.9)),
        (13.082, 4.58, (1.60311, 60.6)),  # 10
        (-41.541, 1.5, None),
        (0.0, d12, None),  # 12: stop
        (-405.155, 1.8, (1.58913, 61.2)),
        (32.023, d14, None),
        (-82.084, 1.2, (1.58306, 30.2)),  # 15
        (-116.465, 0.37, None),
        (20.131, 2.63, (1.48749, 70.2)),
        (36.983, d18, None),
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
