"""US8599493B2/example-4: zoom lens, 14 elements, 3.65 to 41.4 mm, f/1.65 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d12, d18, d23, d28, d30
    1: (3.65, 1.65, 39.46, 0.7, 32.43, 7.85, 7.28, 0.47919),
    2: (18.78, 2.68, 9.08, 23.45, 9.69, 3.66, 11.47, 0.47384),
    3: (41.4, 3.0, 4.14, 30.63, 2.5, 5.15, 9.98, 0.465249),
}

ASPHERES = {  # surface: K, A3, A4, ... A9
    20: (-0.837642, 6.94049e-05, 0.0, 1.07499e-05, 0.0, -1.69733e-08, 0.0, 9.18329e-10),
    21: (0.0, 8.77406e-05, 0.0, 1.98132e-05, 0.0, -2.83062e-07, 0.0, 2.65667e-09),
}  # fmt: skip


def rows(d12, d18, d23, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (79.163, 1.8, (1.84666, 23.9)),  # 1
        (36.085, 8.93, None),
        (-130.078, 3.05, (1.48749, 70.2)),
        (-59.523, 2.36, None),
        (-39.084, 1.7, (1.8061, 33.3)),  # 5
        (-165.779, 1.0, None),
        (-133.101, 4.29, (1.7725, 49.6)),
        (-46.711, 0.2, None),
        (55.726, 6.14, (1.60311, 60.6)),
        (-119.611, 0.15, None),  # 10
        (31.791, 4.14, (1.60311, 60.6)),
        (103.781, d12, None),
        (51.01, 0.7, (1.83481, 42.7)),
        (7.589, 4.55, None),
        (-26.077, 0.6, (1.804, 46.6)),  # 15
        (21.153, 0.59, None),
        (16.354, 2.7, (1.92286, 18.9)),
        (207.3, d18, None),
        (0.0, 0.8, None),  # 19: stop
        (9.088, 3.81, (1.58313, 59.4)),  # 20
        (-148.405, 2.04, None),
        (18.997, 0.7, (1.834, 37.2)),
        (8.238, d23, None),
        (13.621, 1.64, (1.60311, 60.6)),
        (-27.967, 0.18, None),  # 25
        (21.806, 2.07, (1.60311, 60.6)),
        (-12.812, 0.6, (1.84666, 23.9)),
        (71.718, d28, None),
        (0.0, 4.2, (1.51633, 64.1)),
        (0.0, d30, None),  # 30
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
