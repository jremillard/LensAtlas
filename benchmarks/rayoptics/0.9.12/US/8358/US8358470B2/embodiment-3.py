"""US8358470B2/embodiment-3: zoom lens, 23 elements, 4.47 to 89.44 mm, f/1.45 to 1.46. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d20, d23
    1: (4.47, 1.45, 33.86, 0.85, 55.23, 4.73),
    2: (8.94, 1.45, 18.54, 22.26, 30.79, 7.76),
    3: (18.16, 1.45, 9.38, 36.83, 13.88, 10.1),
    4: (59.63, 1.45, 2.88, 50.73, 3.5, 6.58),
    5: (89.44, 1.46, 1.92, 53.23, 5.98, 1.61),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (8.5886, -4.50041e-07, 7.05382e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-248.45, 2.3, (1.7495, 35.3)),  # 1
        (209.479, 5.49, None),
        (391.268, 2.3, (1.80518, 25.4)),
        (121.284, 13.79, (1.603, 65.4)),
        (-162.815, 7.48, None),  # 5
        (127.51, 7.34, (1.43875, 94.9)),
        (-55946.739, 0.15, None),
        (106.101, 6.89, (1.618, 63.3)),
        (865.964, 0.15, None),
        (69.05, 5.83, (1.72916, 54.7)),  # 10
        (158.452, d11, None),
        (228.519, 0.7, (1.883, 40.8)),
        (16.094, 5.93, None),
        (-123.223, 6.59, (1.80518, 25.4)),
        (-15.129, 0.7, (1.755, 52.3)),  # 15
        (30.692, 0.68, None),
        (23.413, 5.61, (1.60342, 38)),
        (-39.635, 0.88, None),
        (-24.853, 0.7, (1.83481, 42.7)),
        (-134.691, d20, None),  # 20
        (-28.312, 0.7, (1.7432, 49.3)),
        (46.74, 2.8, (1.84666, 23.8)),
        (-2634.956, d23, None),
        (0.0, 1.3, None),  # 24: stop
        (360.024, 4.38, (1.65844, 50.9)),  # 25
        (-34.891, 0.15, None),
        (93.089, 2.2, (1.48749, 70.2)),
        (-3728.151, 0.15, None),
        (89.504, 6.0, (1.51633, 64.1)),
        (-32.08, 1.8, (1.883, 40.8)),  # 30
        (-210.91, 25.46, None),
        (-61.54, 2.52, (1.72, 50.2)),
        (44.099, 0.7, None),
        (75.791, 7.05, (1.48749, 70.2)),
        (-21.125, 4.04, (1.84666, 23.8)),  # 35
        (-29.468, 1.03, None),
        (36.936, 6.04, (1.48749, 70.2)),
        (-49.87, 1.52, None),
        (28.447, 3.95, (1.497, 81.5)),
        (145.824, 1.69, None),  # 40
        (-78.347, 2.0, (1.84666, 23.8)),
        (-125.645, 5.0, None),
        (0.0, 21.0, (1.70154, 41.2)),
        (0.0, 6.75, (1.5168, 64.2)),
        (0.0, 6.59, None),  # 45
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
