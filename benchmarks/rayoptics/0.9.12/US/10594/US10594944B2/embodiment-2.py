"""US10594944B2/embodiment-2: zoom lens, 17 elements, 24.68 to 101.9 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d25, d31
    1: (24.68, 4.12, 41.24, 2.67, 22.86, 2.0, 10.99, 38.5),
    2: (49.9, 4.12, 23.44, 19.61, 10.15, 6.85, 6.14, 48.56),
    3: (101.9, 4.12, 11.99, 36.35, 2.8, 10.58, 2.42, 63.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 8.04111e-06, -2.38439e-08, 7.86059e-12, 1.10211e-13, -1.50875e-16),
    7: (0.0, -3.07786e-08, -7.72062e-08, 8.40874e-10, -8.38088e-12, 1.69016e-14),
    21: (0.0, -8.14003e-06, 3.32447e-09, 1.2839e-10, -4.82709e-13, 2.03584e-15),
    25: (0.0, -8.90655e-06, 6.94539e-09, -3.02307e-11, 1.65876e-13, 0.0),
    26: (0.0, -3.96885e-06, 1.12148e-08, 1.52759e-12, -1.03181e-14, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d25, d31):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (224.088, 1.8, (1.84666, 23.9)),  # 1
        (71.763, 7.85, (1.72916, 54.7)),
        (1901.257, 0.15, None),
        (52.18, 5.79, (1.804, 46.6)),
        (108.146, d5, None),  # 5
        (112.099, 1.6, (1.85135, 40.1)),
        (14.484, 7.31, None),
        (-42.223, 1.1, (1.91082, 35.3)),
        (67.006, 0.25, None),
        (39.222, 4.57, (1.92286, 20.9)),  # 10
        (-44.946, 0.6, None),
        (-33.023, 1.1, (1.883, 40.8)),
        (-166.305, d13, None),
        (0.0, 0.2, None),
        (43.28, 4.25, (1.6516, 58.5)),  # 15
        (-516.529, 3.15, None),
        (0.0, 0.2, None),  # 17: stop
        (34.987, 1.4, (2.00069, 25.5)),
        (15.316, 8.81, (1.744, 44.8)),
        (162.173, 0.51, None),  # 20
        (38.542, 5.59, (1.58313, 59.4)),
        (-48.678, d22, None),
        (-44.61, 3.41, (1.84666, 23.9)),
        (-16.079, 1.0, (1.76802, 49.2)),
        (34.698, d25, None),  # 25
        (44.647, 1.3, (1.8322, 40.1)),
        (23.373, 10.86, (1.59522, 67.7)),
        (-29.94, 0.2, None),
        (-75.179, 6.88, (1.497, 81.5)),
        (-19.678, 1.6, (2.001, 29.1)),  # 30
        (-40.793, d31, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.68, None),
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
