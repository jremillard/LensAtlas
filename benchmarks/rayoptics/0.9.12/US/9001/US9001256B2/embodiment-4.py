"""US9001256B2/embodiment-4: zoom lens, 28 elements, 34 to 255 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d20, d26, d30, d33
    1: (34.0, 2.7, 24.58, 1.12, 19.4, 83.52, 2.0),
    2: (102.47, 2.7, 8.63, 65.93, 7.71, 22.33, 10.06),
    3: (255.0, 2.7, 3.49, 97.53, 2.02, 4.84, 1.65),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    21: (21.567, -8.05605e-07, -3.58385e-07, -1.1899e-08, -5.56407e-11, 2.776e-11, -1.66067e-12, -6.20819e-15, 1.05419e-15, 1.74173e-17, -9.86185e-19),
    30: (-21212.7, -1.03485e-06, -1.66067e-07, -2.96554e-08, 9.63198e-10, 1.12857e-11, 1.15647e-12, -1.56984e-13, 1.54902e-15, 1.32849e-16, -2.67831e-18),
}  # fmt: skip


def rows(d20, d26, d30, d33):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-530.376, 3.6, (1.6968, 55.5)),  # 1
        (165.378, 0.19, None),
        (161.194, 12.02, (1.84666, 23.8)),
        (352.064, 16.78, None),
        (-260.922, 3.3, (1.6968, 55.5)),  # 5
        (4499.165, 1.95, None),
        (3870.394, 16.59, (1.59522, 67.7)),
        (-182.368, 0.18, None),
        (199.557, 3.5, (1.80518, 25.4)),
        (129.95, 0.35, None),  # 10
        (129.504, 18.86, (1.43875, 94.9)),
        (-1216.762, 19.97, None),
        (242.465, 12.5, (1.43387, 95.1)),
        (-537.542, 3.66, None),
        (-245.337, 3.3, (1.72047, 34.7)),  # 15
        (0.0, 0.2, None),
        (327.997, 10.17, (1.59522, 67.7)),
        (-585.797, 0.2, None),
        (155.419, 10.72, (1.59522, 67.7)),
        (1296.787, d20, None),  # 20
        (165.395, 2.0, (1.7725, 49.6)),
        (37.146, 14.11, None),
        (-77.559, 1.78, (1.5924, 68.3)),
        (113.504, 0.2, None),
        (73.918, 7.29, (1.7552, 27.5)),  # 25
        (-296.384, d26, None),
        (-277.366, 3.96, (1.738, 32.3)),
        (-79.369, 2.01, None),
        (-56.263, 1.78, (1.7725, 49.6)),
        (-2657.308, d30, None),  # 30
        (-66.369, 1.78, (1.804, 46.6)),
        (193.076, 4.48, (1.92286, 18.9)),
        (-759.765, d33, None),
        (0.0, 1.04, None),  # 34: stop
        (223.177, 6.68, (1.62041, 60.3)),  # 35
        (-68.375, 0.15, None),
        (225.08, 4.68, (1.62041, 60.3)),
        (-127.203, 0.15, None),
        (154.994, 8.66, (1.497, 81.5)),
        (-57.05, 1.4, (2.00069, 25.5)),  # 40
        (-5844.896, 0.12, None),
        (43.453, 7.9, (1.618, 63.3)),
        (1709.456, 26.85, None),
        (-161.109, 0.9, (1.90366, 31.3)),
        (27.23, 5.9, (1.92286, 18.9)),  # 45
        (-1056.595, 7.71, None),
        (-41.739, 0.9, (2.0033, 28.3)),
        (57.854, 4.0, None),
        (-159.857, 4.09, (1.51633, 64.1)),
        (-42.842, 0.12, None),  # 50
        (413.643, 7.0, (1.51633, 64.1)),
        (-46.752, 1.0, None),
        (45.952, 7.0, (1.48749, 70.2)),
        (322.72, 48.98, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
