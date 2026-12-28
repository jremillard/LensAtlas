"""US9946054B2/example-2: zoom lens, 15 elements, 3.9 to 255 mm, f/3.5 to 6.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d24, d27
    1: (3.9, 3.5, 39.17, 0.75, 32.86, 13.38, 2.0, 2.88, 9.0),
    2: (31.53, 5.7, 7.01, 44.84, 3.7, 10.44, 8.32, 16.77, 10.05),
    3: (255.0, 6.69, 0.87, 70.29, 0.66, 0.56, 12.76, 22.31, 5.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -8.8667e-05, 5.68922e-07, -5.36819e-08),
    16: (0.0, 8.46965e-05, 6.80374e-07, -5.79594e-08),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.232, 1.4, (1.91082, 35.3)),  # 1
        (52.771, 5.37, (1.497, 81.5)),
        (-420.406, 0.05, None),
        (48.381, 4.03, (1.497, 81.5)),
        (216.694, d5, None),  # 5
        (229.85, 0.7, (1.83481, 42.7)),
        (8.332, 3.9, None),
        (-70.021, 0.55, (1.804, 46.6)),
        (70.021, 1.35, None),
        (-24.945, 0.55, (1.83481, 42.7)),  # 10
        (121.408, 0.05, None),
        (25.636, 1.71, (1.95906, 17.5)),
        (-151.151, d13, None),
        (0.0, d14, None),  # 14: stop
        (9.885, 2.8, (1.55332, 71.7)),  # 15
        (-53.041, 1.88, None),
        (26.863, 0.5, (1.7725, 49.6)),
        (9.379, 0.48, None),
        (11.452, 0.5, (1.80518, 25.4)),
        (8.167, 3.7, (1.497, 81.5)),  # 20
        (-18.467, d21, None),
        (-82.609, 0.35, (1.7725, 49.6)),
        (7.654, 1.3, (1.68893, 31.1)),
        (16.606, d24, None),
        (21.561, 2.76, (1.65844, 50.9)),  # 25
        (-16.819, 0.46, (1.95906, 17.5)),
        (-26.253, d27, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.4, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
