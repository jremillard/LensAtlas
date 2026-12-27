"""US12591121B2/example-8: zoom lens, 24 elements, 206 to 679 mm, f/5.6 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d26, d31, d34, d38, d40
    1: (206.0, 5.6, 5.87, 29.369, 73.022, 4.115, 2.5, 21.782, 6.656, 60.545),
    2: (349.178, 5.667, None, 54.807, 45.442, 5.698, 2.5, 25.652, 3.524, 60.366),
    3: (679.0, 7.7, None, 61.392, 1.0, 4.2, 8.85, 61.893, 0.2, 60.455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    35: (1.0, 6.23272e-07, 4.5742e-10, -8.07994e-13, 1.79217e-15),
}  # fmt: skip


def rows(d7, d15, d26, d31, d34, d38, d40):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (199.65699, 5.5, (1.48749, 70.32)),  # 1
        (870.00053, 0.2, None),
        (120.33194, 10.0, (1.496997, 81.61)),
        (27574.902, 22.0, None),
        (134.38217, 7.1, (1.496997, 81.61)),  # 5
        (-720.08206, 2.0, (1.806099, 33.27)),
        (157.03441, d7, None),
        (228.93734, 6.0, (1.84666, 23.8)),
        (-114.21937, 1.5, (1.603, 65.44)),
        (55.94416, 1.524, None),  # 10
        (65.30486, 4.8, (1.80809, 22.74)),
        (-205.54332, 1.2, (1.85026, 32.35)),
        (68.92805, 10.429, None),
        (-64.80801, 1.2, (1.921189, 23.96)),
        (1483.1468, d15, None),  # 15
        (104.99405, 5.8, (1.496997, 81.61)),
        (-89.8211, 0.2, None),
        (123.52811, 4.2, (1.496997, 81.61)),
        (-189.13537, 0.2, None),
        (72.70242, 6.0, (1.487489, 70.44)),  # 20
        (-73.20487, 1.5, (1.903658, 31.32)),
        (192.86458, 19.855, None),
        (0.0, 10.0, None),  # 23: stop
        (-7500.2055, 4.4, (1.854779, 24.8)),
        (-47.26357, 1.0, (1.65844, 50.84)),  # 25
        (50.22911, d26, None),
        (682.82542, 4.0, (1.71999, 50.27)),
        (-84.11431, 1.802, None),
        (34.65118, 4.4, (1.68893, 31.16)),
        (-115.99702, 1.0, (1.86074, 23.08)),  # 30
        (52.01736, d31, None),
        (76.97765, 2.0, (1.68893, 31.16)),
        (-461.73538, 1.0, (1.83481, 42.73)),
        (42.19461, d34, None),
        (-201.45277, 0.1, (1.56093, 36.64)),  # 35
        (-313.00355, 1.0, (1.816, 46.59)),
        (43.36113, 6.5, (1.64769, 33.72)),
        (-66.78891, d38, None),
        (0.0, 1.5, (1.5168, 63.88)),
        (150.0, d40, None),  # 40
        (0.0, 1.6, (1.5168, 63.88)),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl / 1.5168
    # From surface 40, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[39:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
