"""US8743471B2/embodiment-4: zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.49, 3.64026, 40.351, 21.4345, 2.0157, 5.7087, 14.198007),
    2: (24.234, 5.61666, None, 8.2733, 6.2285, 6.678, 14.197976),
    3: (40.5305, 5.8241, None, 0.6, 12.6194, 9.1882, 14.19768),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.32553e-05, -2.96916e-06, 4.30005e-08, -3.53159e-10, 0.0, 0.0),
    4: (0.0, 3.22844e-05, -2.91391e-06, 3.77275e-08, -2.93792e-10, 0.0, 0.0),
    7: (0.0, -3.66178e-05, 1.19556e-06, -5.26568e-08, 6.82463e-10, 0.0, 0.0),
    8: (0.0, 3.52145e-05, 9.19306e-07, -4.75489e-08, 6.62628e-10, 0.0, 0.0),
    15: (0.0, 1e-04, -7.26102e-06, 1.52788e-07, 4.07714e-10, 0.0, 0.0),
    16: (0.0, 1.01829e-04, -6.25821e-06, 8.90426e-08, 8.25375e-10, 0.0, 0.0),
    17: (0.0, -5.80273e-05, 1.02178e-06, -1.20401e-08, 1.3822e-10, -1.4319e-12, 4.6459e-15),
    18: (0.0, -6.267e-05, 5.15668e-07, -2.52254e-09, 6.78134e-11, -1.19011e-12, 4.17696e-15),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.1572, 0.8, (1.91082, 35.2)),  # 1
        (9.8328, 5.7551, None),
        (-23.5919, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (29.7168, 1.4436, (1.94595, 18)),  # 5
        (85.1532, d6, None),
        (12.4225, 2.0568, (1.772, 50)),
        (-228.2432, 1.0, None),
        (0.0, 2.23, None),  # 9: stop
        (39.7153, 1.2813, (1.8061, 33.3)),  # 10
        (6.9518, 2.5655, (1.497, 81.6)),
        (-30.4707, 1.5, None),
        (47.0449, 1.2469, (1.53172, 48.8)),
        (-153.2864, d14, None),
        (-90.5731, 0.3, (1.81, 41)),  # 15
        (14.2664, d16, None),
        (32.7655, 3.3825, (1.81, 41)),
        (-83.3716, d18, None),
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
