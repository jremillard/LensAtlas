"""US8325424B2/table-26: zoom lens, 7 elements, 5.168 to 24.335 mm, f/3.27 to 6.24. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d6, d12, d14, d16
    1: (5.1685, 3.2682, 38.1988, 0.6, 17.4325, 2.4468, 5.6931, 0.509969),
    2: (11.22, 4.15816, None, 8.7177, 7.1763, 7.1761, 5.2289, 0.484622),
    3: (24.3347, 6.23804, None, 12.8658, 1.3, 17.7813, 2.3842, 0.500358),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.3448e-04, -9.96145e-07, 0.0, 0.0),
    4: (-3.3615, 2.01372e-03, -3.87027e-05, 1.15749e-06, -1.4679e-08),
    8: (-0.295367, -2.26495e-04, 2.36597e-05, -8.11256e-06, 8.89822e-07),
    13: (0.0, 3.02355e-05, 2.23022e-06, -5.36111e-08, 0.0),
}  # fmt: skip


def rows(d2, d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.86466, 2.5, (1.72916, 54.7)),  # 1
        (134.8414, d2, None),
        (-248.2668, 1.2, (1.85976, 40.6)),
        (5.75364, 1.94, None),
        (8.39253, 1.7, (1.94595, 18)),  # 5
        (14.57504, d6, None),
        (0.0, 0.0, None),  # 7: stop
        (4.61391, 2.5, (1.77377, 47.2)),
        (-92.73069, 0.4, (1.80518, 25.5)),
        (4.14814, 0.5, None),  # 10
        (16.8312, 1.8, (1.72916, 54.7)),
        (-14.51842, d12, None),
        (165.0859, 1.8, (2.0017, 20.6)),
        (-32.87752, d14, None),
        (0.0, 1.0, (1.5168, 64.2)),  # 15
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
