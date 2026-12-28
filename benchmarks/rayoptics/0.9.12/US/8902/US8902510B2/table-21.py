"""US8902510B2/table-21: zoom lens, 9 elements, 5.14 to 14.89 mm, f/2.8 to 4.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d17, d21
    1: (5.14, 2.8, 46.0, 24.161, 9.998, 0.529257),
    2: (10.01, 3.6, 25.4, 8.022, 15.997, 0.527909),
    3: (14.89, 4.5, 17.5, 2.432, 22.015, 0.527525),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.151e-05, -1.687e-07, -2.832e-09),
    11: (0.0, -4.515e-05, -6.491e-07, 0.0),
    12: (0.0, 2.141e-04, -3.737e-06, 9.595e-08),
    16: (0.0, 3.267e-04, -6.583e-06, 0.0),
    17: (0.0, 4.926e-04, 5.546e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.31, 1.637, (1.804, 39.7)),  # 1
        (15.604, 0.2, (1.52972, 42.7)),
        (12.698, 1.505, None),
        (18.24, 1.2, (1.83481, 41.5)),
        (8.984, 4.375, None),  # 5
        (-70.473, 1.518, (1.7725, 49.6)),
        (13.085, 3.0, None),
        (19.22, 2.562, (1.84666, 23.8)),
        (163.157, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (8.612, 5.11, (1.497, 81.6)),
        (-47.815, 0.297, None),
        (16.646, 3.694, (1.497, 81.6)),
        (-14.006, 2.02, (1.834, 37.3)),
        (11.153, 0.278, None),  # 15
        (14.185, 2.41, (1.55332, 71.7)),
        (-19.638, d17, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.62, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
        (0.0, d21, None),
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
