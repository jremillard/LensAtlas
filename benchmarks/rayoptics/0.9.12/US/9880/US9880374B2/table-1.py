"""US9880374B2/table-1: zoom lens, 19 elements, 71.847 to 194.907 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d7, d14, d24, d29
    1: (71.847, 4.12, 15.9, 2.0, 2.0, 19.417, 6.818, 6.412),
    2: (119.965, 4.12, None, 31.533, 11.136, 10.281, 6.598, 6.632),
    3: (194.907, 4.12, None, 49.221, 19.417, 2.0, 3.0, 10.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -6.1788e-06, -3.7337e-08, 3.3864e-10, -1.2294e-12),
    22: (0.0, 1.5086e-06, -4.6567e-08, 3.3627e-10, -1.2105e-12),
}  # fmt: skip


def rows(d5, d7, d14, d24, d29):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.0, 2.0, (1.834, 37.35)),  # 1
        (57.239, 9.276, (1.497, 81.61)),
        (320.539, 0.2, None),
        (73.168, 8.392, (1.437, 95.1)),
        (-3965.989, d5, None),  # 5
        (1541.496, 2.39, (1.8467, 23.78)),
        (-170.858, d7, None),
        (492.161, 1.2, (1.8348, 42.72)),
        (27.046, 2.455, None),
        (36.916, 1.2, (1.5168, 64.2)),  # 10
        (21.061, 3.879, (1.7618, 26.61)),
        (68.978, 2.509, None),
        (-44.669, 1.2, (1.9004, 37.37)),
        (-332.526, d14, None),
        (56.572, 3.085, (1.9108, 35.25)),  # 15
        (-211.213, 2.0, None),
        (0.0, 12.559, None),  # 17: stop
        (34.445, 5.018, (1.497, 81.61)),
        (-32.165, 1.5, (1.9212, 23.96)),
        (41.507, 2.918, None),  # 20
        (44.633, 3.964, (1.5831, 59.46)),
        (-63.99, 4.011, None),
        (140.427, 3.065, (2.0006, 25.46)),
        (-71.525, d24, None),
        (54.961, 2.899, (1.8467, 23.78)),  # 25
        (-211.629, 1.0, (1.9108, 35.25)),
        (21.897, 3.828, None),
        (-45.718, 1.2, (1.497, 81.61)),
        (-96.685, d29, None),
        (186.962, 4.049, (1.8467, 23.78)),  # 30
        (-69.978, 0.2, None),
        (65.001, 1.5, (1.8348, 42.72)),
        (35.194, 6.473, None),
        (-24.851, 1.5, (1.8467, 23.78)),
        (-30.996, 24.383, None),  # 35
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
