"""US10120173B2/embodiment-2: zoom lens, 18 elements, 11.39 to 222.04 mm, f/4.12 to 4.84. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d13, d15, d25, d28, d33
    1: (11.39, 4.12, 35.6, 1.25, 6.09, 45.09, 2.06, 18.16, 12.03),
    2: (61.47, 4.63, None, 35.33, 5.37, 11.72, 9.89, 10.61, 11.75),
    3: (222.04, 4.84, None, 49.94, 1.23, 1.26, 4.41, 16.79, 11.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-1.12535, -2.56278e-05, 5.485e-08, -4.2751e-10),
    11: (-6.36388, -2.46799e-05, 1.11088e-07, -2.45457e-10),
    17: (-0.248049, -1.31894e-05, 2.64986e-09, 8.6289e-10),
    18: (-854.422, 2.95116e-05, 1.13204e-08, 4.58515e-10),
}  # fmt: skip


def rows(d7, d13, d15, d25, d28, d33):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (178.057, 1.96, (1.834, 37.2)),  # 1
        (60.001, 7.86, (1.43875, 94.9)),
        (-272.136, 0.17, None),
        (57.855, 5.83, (1.497, 81.5)),
        (-3611.688, 0.17, None),  # 5
        (57.398, 3.43, (1.53775, 74.7)),
        (141.092, d7, None),
        (-2080.933, 0.81, (1.883, 40.8)),
        (13.493, 5.5, None),
        (-23.944, 0.67, (1.788, 47.4)),  # 10
        (57.657, 0.17, None),
        (43.172, 2.83, (1.92286, 18.9)),
        (-45.354, d13, None),
        (-28.939, 0.6, (1.788, 47.4)),
        (-56.254, d15, None),  # 15
        (0.0, 1.24, None),  # 16: stop
        (13.007, 3.0, (1.58313, 59.4)),
        (-257.031, 2.89, None),
        (35.108, 0.6, (1.91082, 35.3)),
        (12.563, 0.46, None),  # 20
        (16.699, 2.44, (1.497, 81.5)),
        (-62.916, 0.17, None),
        (19.387, 0.6, (1.883, 40.8)),
        (13.631, 2.78, (1.43875, 94.9)),
        (-45.218, d25, None),  # 25
        (158.534, 1.33, (2.00069, 25.5)),
        (-20.449, 0.6, (1.883, 40.8)),
        (13.888, d28, None),
        (-49.729, 2.35, (1.53775, 74.7)),
        (-12.812, 0.6, (1.95375, 32.3)),  # 30
        (-42.155, 0.58, None),
        (43.037, 2.61, (1.6398, 34.5)),
        (-29.595, d33, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
