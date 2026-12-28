"""US7006302B2/example-2: zoom lens, 8 elements, 39.316 to 144.834 mm, f/6.08 to 13.35. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17
    1: (39.316, 6.08, 28.183, 2.84, 11.33, 7.92),
    2: (101.889, 10.19, 11.655, 13.62, 4.11, 32.24),
    3: (144.834, 13.35, 8.31, 15.87, 2.22, 48.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.7411e-04, 1.39568e-06, 4.03763e-08, -2.23921e-09),
    11: (0.0, 2.62578e-04, -1.36142e-08, 8.34257e-08, -1.93909e-09),
    14: (0.0, 3.50621e-04, -5.63426e-06, 5.37895e-08, -1.0554e-10),
    15: (0.0, 2.02303e-04, -4.5568e-06, 2.86169e-08, -1.31936e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.918, 1.1, (1.84666, 23.78)),  # 1
        (13.132, 0.2, None),
        (13.355, 3.51, (1.497, 81.54)),
        (132.316, d4, None),
        (-17.623, 0.9, (1.7859, 44.2)),  # 5
        (11.833, 2.84, (1.62004, 36.26)),
        (-15.558, 0.9, None),
        (0.0, 3.56, None),  # 8: stop
        (0.0, 3.45, None),
        (-81.815, 1.71, (1.52542, 55.78)),  # 10
        (-48.532, 2.37, None),
        (27.445, 3.85, (1.48749, 70.23)),
        (-21.433, d13, None),
        (-11.632, 2.19, (1.52542, 55.78)),
        (-12.926, 0.65, None),  # 15
        (-12.196, 1.5, (1.7725, 49.6)),
        (381.564, d17, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
