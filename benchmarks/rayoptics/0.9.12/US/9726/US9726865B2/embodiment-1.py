"""US9726865B2/embodiment-1: zoom lens, 16 elements, 28.7 to 102.38 mm, f/3.6 to 5.7. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (28.7, 3.6, 38.1, 3.978, 17.516, 2.15, 9.416, 43.834965),
    2: (54.99, 4.6, 21.1, 21.488, 7.822, 6.879, 4.688, 57.554152),
    3: (102.38, 5.7, 11.7, 38.964, 1.9, 9.716, 1.85, 74.988048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.315e-05, 7.792e-09, -1.085e-10, 6.816e-13),
    24: (0.0, -1.28e-05, -1.703e-08, 6.628e-10, 4.269e-13),
    25: (0.0, 9.22e-06, 2.232e-08, -1.534e-10, 3.866e-12),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1208.96, 1.96, (1.84666, 23.8)),  # 1
        (110.306, 5.07, (1.816, 46.6)),
        (-518.616, 0.1, None),
        (49.637, 3.91, (1.816, 46.6)),
        (79.494, d5, None),  # 5
        (81.778, 0.15, (1.52972, 42.7)),
        (64.271, 1.1, (1.883, 40.8)),
        (14.655, 5.69, None),
        (-43.844, 0.82, (1.72916, 54.7)),
        (47.989, 0.48, None),  # 10
        (29.516, 4.71, (1.72825, 28.5)),
        (-29.402, 0.71, None),
        (-21.069, 0.8, (1.788, 47.4)),
        (-58.831, d14, None),
        (0.0, 0.91, None),  # 15: stop
        (31.214, 2.75, (1.6968, 55.5)),
        (-171.68, 0.1, None),
        (28.446, 1.04, (1.8, 29.9)),
        (13.443, 5.4, (1.497, 81.6)),
        (-100.868, d20, None),  # 20
        (-39.83, 0.8, (1.60311, 60.7)),
        (24.992, 1.72, (1.84666, 23.8)),
        (62.616, d23, None),
        (63.837, 6.0, (1.58913, 61.2)),
        (-25.726, 0.77, None),  # 25
        (-174.966, 1.0, (1.72047, 34.7)),
        (18.437, 5.76, (1.618, 63.4)),
        (142.496, d28, None),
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
