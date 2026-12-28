"""US8854504B2/example-5: zoom lens, 9 elements, 18.53 to 53.93 mm, f/3.51 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d18
    1: (18.53, 3.51, 36.4, 24.2, 4.39, 11.21, 18.5),
    2: (31.27, 4.3, 23.6, 9.36, 9.23, 6.37, 28.71),
    3: (53.93, 5.88, 14.21, 1.2, 13.85, 1.75, 47.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.03462e-05, -9.15278e-09, 5.32403e-11, 0.0),
    14: (0.0, -1.84903e-05, 5.43932e-07, -7.69363e-09, 0.0),
    16: (0.0, 5.18742e-05, -5.01621e-08, 1.91723e-09, -6.36803e-12),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.644, 1.3, (1.7859, 44.2)),  # 1
        (14.52, 6.52, None),
        (-61.168, 1.1, (1.7725, 49.6)),
        (48.244, 0.25, None),
        (26.532, 2.09, (1.94595, 18)),  # 5
        (56.907, d6, None),
        (30.119, 1.77, (1.58313, 59.4)),
        (-387.552, 5.46, None),
        (25.521, 0.8, (1.84666, 23.9)),
        (12.932, 3.63, (1.6968, 55.5)),  # 10
        (-102.805, 2.0, None),
        (0.0, d12, None),  # 12: stop
        (230.938, 1.8, (1.55332, 71.7)),
        (25.036, d14, None),
        (105.356, 1.2, (1.58306, 30.2)),  # 15
        (65.266, 0.91, None),
        (20.759, 2.89, (1.6393, 44.9)),
        (44.624, d18, None),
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
