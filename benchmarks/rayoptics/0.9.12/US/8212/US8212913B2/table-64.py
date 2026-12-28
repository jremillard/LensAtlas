"""US8212913B2/table-64: zoom lens, 12 elements, 4.749 to 85.443 mm, f/2.92 to 4.58. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d24
    1: (4.7492, 2.92218, 38.8061, 0.4, 27.7989, 4.6967, 6.2669, 0.883675),
    2: (26.3755, 3.78528, 7.5754, 20.5746, 6.0791, 4.7259, 13.9571, 0.823421),
    3: (85.4432, 4.58117, 2.3477, 30.2663, 2.0, 20.5759, 4.2825, 0.816643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.66004e-05, -1.45229e-07, -5.14788e-09, 3.03201e-11),
    7: (0.0, 5.51384e-05, -2.11529e-06, 2.02129e-07, -3.15395e-09),
    15: (0.0, -5.62097e-04, 8.70517e-06, -2.31793e-06, 7.04998e-08),
    18: (0.0, -1.98764e-06, 1.51815e-06, 1.20687e-08, -1.25213e-09),
    22: (0.0, 2.17766e-03, -1.2533e-04, 5.84247e-06, -1.08289e-07),
}  # fmt: skip


def rows(d5, d11, d17, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.679, 1.15, (1.84666, 23.8)),  # 1
        (33.8583, 5.331, (1.497, 81.6)),
        (-520.7563, 0.14, None),
        (29.0692, 3.4, (1.72916, 54.7)),
        (69.9408, d5, None),  # 5
        (205.6764, 1.4, (1.8047, 41)),
        (7.6055, 4.02, None),
        (-29.0941, 0.8, (1.7725, 49.6)),
        (13.882, 0.8911, None),
        (14.6918, 2.1, (1.92286, 20.9)),  # 10
        (247.1848, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (6.8427, 2.0, (1.497, 81.6)),
        (161.7114, 2.6, None),
        (12.8698, 1.7, (1.74993, 45.4)),  # 15
        (-12.1779, 0.45, (1.8061, 33.3)),
        (9.0204, d17, None),
        (17.7045, 2.6, (1.60602, 57.4)),
        (-14.3378, 0.55, (1.68893, 31.2)),
        (-57.2116, d20, None),  # 20
        (-10.2777, 0.95, (1.53116, 56)),
        (-6.687, 0.6, None),
        (0.0, 0.9, (1.51633, 64)),
        (0.0, d24, None),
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
