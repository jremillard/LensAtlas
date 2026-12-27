"""US8446520B2/embodiment-2: zoom lens, 8 elements, 4.659 to 10.337 mm, f/2.48 to 3.39. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d14, d16, d18
    1: (4.6594, 2.48, 48.6081, 20.5602, 4.6413, 4.3469, 2.5938, 0.880111),
    2: (6.9418, 2.84, None, 8.4927, 4.2277, 5.5163, 3.7647, 0.883599),
    3: (10.3371, 3.39, None, 1.5, 2.9, 8.1536, 5.0428, 0.85886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.90619, 3.22023e-04, -1.23588e-06, 8.6436e-09, -3.70529e-12, 0.0),
    3: (0.0, -1.46549e-05, 1.71224e-07, 0.0, 0.0, 0.0),
    5: (-0.576319, -5.22325e-06, -4.56173e-06, 4.04842e-07, -1.50861e-08, 0.0),
    10: (0.0, -3.51812e-04, 1.11646e-05, -1.26405e-06, 4.22889e-08, 0.0),
    16: (0.0, 9.2393e-05, 2.18939e-05, -2.29808e-06, 9.53998e-08, -1.47284e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (248.891, 1.85, (1.68966, 53)),  # 1
        (7.266, 5.724, None),
        (16.572, 1.55, (1.99537, 20.7)),
        (22.766, d4, None),
        (10.284, 1.424, (1.8047, 41)),  # 5
        (-43.928, 0.699, None),
        (-59.566, 0.8, (1.8061, 33.3)),
        (11.223, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (10.087, 2.65, (1.68863, 52.8)),  # 10
        (-29.303, 0.3, None),
        (15.18, 1.54, (1.883, 40.8)),
        (-10.531, 0.4, (1.72825, 28.3)),
        (6.046, d14, None),
        (11.5, 2.3, (1.51443, 63.3)),  # 15
        (-116.955, d16, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d18, None),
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
