"""US12517333B2/example-6: zoom lens, 11 elements, 20.61 to 58.5 mm, f/4.64 to 6.49. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16, d19, d21, d23
    1: (20.61, 4.64, 50.829, 46.04, 2.3, 7.15, 9.71, 1.3, 10.49),
    2: (39.47, 5.88, None, 13.39, 4.06, 9.97, 5.12, 18.46, 11.09),
    3: (58.5, 6.49, None, 1.02, 5.83, 10.76, 2.57, 35.61, 11.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.47198e-05, -8.08847e-08, 1.65476e-10, -1.37297e-13, 3.16753e-17),
    4: (-8617.13, 1.91654e-05, -6.74993e-08, 7.58767e-11, 1.07307e-13, -2.66741e-16),
    14: (0.0, -9.45333e-06, 1.17313e-07, -6.37183e-12, 2.95045e-11, 0.0),
    20: (0.0, -1.23685e-04, 4.03138e-07, 6.98371e-10, -1.74137e-11, 5.43473e-14),
    21: (0.0, -1.34776e-04, 5.78897e-07, -1.36238e-09, -2.66916e-12, 1.50537e-14),
}  # fmt: skip


def rows(d6, d13, d16, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (91.05, 1.4, (1.63854, 55.4)),  # 1
        (22.276, 17.49, None),
        (-59.262, 2.8, (1.5311, 55.9)),
        (-858.745, 0.15, None),
        (46.234, 3.3, (1.92286, 20.9)),  # 5
        (79.048, d6, None),
        (21.043, 4.64, (1.804, 46.5)),
        (172.624, 2.15, None),
        (-5060.863, 4.0, (1.73037, 32.2)),
        (13.782, 0.37, None),  # 10
        (17.389, 4.12, (1.755, 52.3)),
        (-278.333, 1.71, None),
        (0.0, d13, None),  # 13: stop
        (-66.256, 1.2, (1.82165, 24)),
        (-282.44, 3.65, None),  # 15
        (0.0, d16, None),
        (-129.496, 4.64, (1.59522, 67.7)),
        (-13.532, 1.0, (1.72916, 54.7)),
        (-22.824, d19, None),
        (110.948, 2.98, (1.5311, 55.9)),  # 20
        (29.174, d21, None),
        (154.476, 2.41, (1.98612, 16.5)),
        (-14900.415, d23, None),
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
