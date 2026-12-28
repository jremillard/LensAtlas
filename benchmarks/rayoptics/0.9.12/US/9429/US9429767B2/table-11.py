"""US9429767B2/table-11: zoom lens, 10 elements, 4.1 to 19.6 mm, f/2.48 to 5.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d26
    1: (4.1, 2.48, 37.36, 14.118, 1.689, 1.5, 0.371162),
    2: (8.96, 3.97, 19.07, 6.904, 1.987, 8.416, 0.374937),
    3: (19.6, 5.8, 8.92, 0.33, 11.792, 5.185, 0.377986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.1146e-03, 4.88785e-05, -2.35493e-07, -1.14866e-08),
    2: (-0.0743, -1.31304e-03, 1.14737e-05, 5.73374e-07, 1.44426e-07),
    7: (0.0, 8.26077e-05, -1.23182e-05, -2.50536e-07, 1.62564e-07),
    8: (0.0, -1.44275e-04, -1.63341e-05, 8.84396e-07, 4.8206e-08),
    10: (-3.3388, 1.8869e-03, -6.62849e-05, 3.56631e-06, -1.3193e-07),
    11: (0.0, 5.35022e-04, -1.21599e-05, 1.25626e-06, -8.93156e-08),
    19: (0.0, -8.50985e-04, -6.11072e-05, 2.58907e-05, -2.41679e-06),
    20: (0.0, -5.5273e-04, -2.8761e-05, 1.87358e-05, -1.76234e-06),
    21: (0.0, 5.45326e-04, -3.20044e-04, 1.87647e-05, -9.34587e-07),
    22: (0.0, 8.8113e-04, -3.0826e-04, 1.4798e-05, -5.40578e-07),
}  # fmt: skip


def rows(d8, d16, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (413.329, 0.4, (1.61881, 63.9)),  # 1
        (4.998, 1.9, None),
        (0.0, 4.0, (2.001, 29.1)),
        (0.0, 0.045, None),
        (79.636, 1.058, (1.94594, 18)),  # 5
        (-20.687, 0.298, None),
        (-13.296, 0.6, (1.88202, 37.2)),
        (-3858.572, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.528, 1.95, (1.55332, 71.7)),  # 10
        (-16.564, 0.116, None),
        (10.067, 1.369, (1.497, 81.6)),
        (-78.48, 0.8, (1.91082, 35.3)),
        (5.098, 0.59, None),
        (8.443, 1.434, (1.59349, 67)),  # 15
        (-12.399, d16, None),
        (-11.639, 0.637, (1.92286, 20.9)),
        (-7.921, 0.735, None),
        (-10.671, 0.5, (1.80139, 45.5)),
        (20.826, d20, None),  # 20
        (-719.475, 1.511, (1.54358, 55.7)),
        (-10.717, 0.87, None),
        (0.0, 4.6, (1.7725, 49.6)),
        (0.0, 0.2, None),
        (0.0, 0.21, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
