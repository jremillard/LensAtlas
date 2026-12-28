"""US8625204B2/example-3: zoom lens, 8 elements, 4.39 to 41.7 mm, f/2.97 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (4.39, 2.97, 37.19, 0.7, 15.24, 3.65, 3.16),
    2: (10.03, 4.0, 21.12, 4.69, 5.46, 5.48, 6.5),
    3: (41.7, 6.08, 5.31, 23.68, 0.68, 18.94, 5.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (165.312, 1.43783e-04, 3.47224e-06, -2.0788e-07, 1.97588e-09),
    5: (-0.287386, 3.90291e-04, 1.67461e-05, 5.8163e-07, -2.54468e-08),
    11: (-0.105698, -7.23727e-04, 6.17574e-05, -1.38176e-05, 1.89643e-06),
    12: (-46.8533, 4.0389e-04, 1.12883e-04, -1.86634e-05, 2.74382e-06),
    16: (-2.22524, 3.24893e-04, -4.15533e-06, -2.09679e-06, 1.59232e-07),
    17: (-3.78909, 1.8504e-04, 1.07268e-05, -4.24845e-06, 2.54174e-07),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.181, 0.7, (2.14352, 17.8)),  # 1
        (20.208, 3.0, (1.6516, 58.5)),
        (124.032, d3, None),
        (101.445, 0.7, (1.85135, 40.1)),
        (6.376, 3.21, None),  # 5
        (-20.647, 0.55, (1.61766, 57.9)),
        (17.962, 0.15, None),
        (12.49, 1.17, (1.94595, 18)),
        (44.187, d9, None),
        (0.0, 0.0, None),  # 10: stop
        (4.42, 1.58, (1.60801, 63.6)),
        (-43.444, 0.25, None),
        (4.964, 0.55, (1.94595, 18)),
        (3.34, 0.73, None),
        (0.0, d15, None),  # 15
        (10.357, 1.28, (1.55332, 71.7)),
        (35.807, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 2.42, None),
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
