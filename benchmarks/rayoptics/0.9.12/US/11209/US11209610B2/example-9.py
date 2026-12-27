"""US11209610B2/example-9: zoom lens, 21 elements, 101.2 to 192.28 mm, f/5.78 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18
    1: (101.2, 5.78, 14.7, 1.25, 24.53, 14.0),
    2: (150.79, 5.78, None, 19.52, 12.37, 7.9),
    3: (192.28, 5.77, None, 27.73, 1.97, 10.09),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    32: (0.0, -3.7251769e-06, 2.6591006e-07, 1.5391363e-07, -1.1371176e-08, -8.7900893e-09, 1.2320512e-09, 7.7099824e-11, -1.978871e-11, 1.5210952e-13, 1.1659869e-13, -3.4853547e-15, -2.8370713e-16, 1.2446849e-17),
    34: (0.0, 1.5573773e-06, -4.6132468e-07, 7.6414525e-08, -4.1610495e-09, -3.0116698e-10, 1.8033078e-11, 3.6730568e-12, -4.5688688e-13, 2.4122583e-14, 8.1701811e-16, -2.3397791e-16, 1.2225388e-17, -1.7303208e-19),
}  # fmt: skip


def rows(d5, d13, d18):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (139.2385, 1.4999, (1.943, 31.27)),  # 1
        (78.7459, 6.6831, (1.497, 81.54)),
        (-306.9858, 0.1, None),
        (60.7921, 5.4372, (1.43875, 94.66)),
        (438.7697, d5, None),  # 5
        (180.6286, 5.8828, (1.801, 34.97)),
        (-49.206, 1.11, (1.58144, 40.75)),
        (29.9894, 6.1079, None),
        (-126.2164, 1.1101, (1.497, 81.54)),
        (40.6033, 2.9999, (1.89286, 20.36)),  # 10
        (102.6092, 4.1639, None),
        (-27.1031, 0.8299, (1.59551, 39.24)),
        (-60.8052, d13, None),
        (-438.6211, 1.9999, (1.80809, 22.76)),
        (-76.0169, 0.1926, None),  # 15
        (176.3717, 2.56, (1.603, 65.44)),
        (-77.8389, 0.7499, (1.95906, 17.47)),
        (-438.7697, d18, None),
        (0.0, 1.0, None),  # 19: stop
        (23.7415, 6.0001, (1.43875, 94.66)),  # 20
        (180.099, 0.15, None),
        (34.673, 3.1575, (1.497, 81.54)),
        (102.2098, 0.55, None),
        (-6908.2955, 0.62, (1.75764, 54.75)),
        (16.785, 6.0101, (1.497, 81.54)),  # 25
        (-438.7696, 6.8001, None),
        (83.3271, 3.8302, (1.64769, 33.79)),
        (-27.2563, 0.7101, (1.618, 63.33)),
        (44.9574, 1.2499, None),
        (-434.9528, 1.0001, (1.91082, 35.25)),  # 30
        (127.052, 12.0001, None),
        (43.9913, 6.0797, (1.50999, 63)),
        (-54.3825, 1.11, (1.59551, 39.24)),
        (-192.8215, 14.3001, None),
        (-23.0904, 1.0, (1.48749, 70.24)),  # 35
        (-38.4602, 47.3266, None),
        (0.0, 3.2, (1.5168, 64.2)),
        (0.0, 1.2292, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
