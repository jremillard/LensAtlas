"""US11137586B2/embodiment-8: zoom lens, 31 elements, 8.7 to 1044 mm, f/1.8 to 5.7. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d12, d19, d28
    1: (8.7, 1.8, 32.3, 2.65, 295.51, 1.73),
    2: (100.0, 1.8, 3.15, 166.32, 104.66, 28.9),
    3: (1044.0, 5.7, 0.3, 205.85, 1.81, 92.23),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1837.97, 1.29958e-06, -7.74148e-10, 5.4007e-13),
    21: (-9.62897, 8.42919e-08, 3.9148e-11, -5.61496e-15),
    27: (2667.95, 1.19175e-07, -1.51584e-10, 2.81676e-14),
}  # fmt: skip


def rows(d12, d19, d28):
    """Surfaces 1 to 59: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-3219.15445, 6.0, (1.83481, 42.74)),  # 1
        (339.2674, 5.59717, None),
        (356.2476, 23.70767, (1.43387, 95.1)),
        (-871.03373, 0.2, None),
        (467.87855, 13.73745, (1.43387, 95.1)),  # 5
        (39813.8754, 25.96905, None),
        (384.96497, 19.32556, (1.43387, 95.1)),
        (-1082.76913, 0.25, None),
        (321.58358, 13.50574, (1.43387, 95.1)),
        (1351.63455, 1.49946, None),  # 10
        (202.07209, 13.83704, (1.43875, 94.66)),
        (427.28548, d12, None),
        (760.08161, 2.2, (2.0033, 28.27)),
        (39.94114, 10.37173, None),
        (-45.16372, 1.4, (1.882997, 40.76)),  # 15
        (119.3926, 8.19008, (1.92286, 18.9)),
        (-48.49175, 0.8049, None),
        (-46.39487, 1.6, (1.816, 46.62)),
        (-169.96654, d19, None),
        (135.90703, 15.91651, (1.618, 63.33)),  # 20
        (-142.70113, 0.2, None),
        (106.01111, 14.73798, (1.59522, 67.74)),
        (-310.53242, 0.2, None),
        (207.22121, 2.3, (1.805181, 25.42)),
        (61.5821, 16.54703, (1.43875, 94.93)),  # 25
        (0.0, 3.0702, None),
        (-2129.44793, 4.87762, (1.603112, 60.64)),
        (-265.82673, d28, None),
        (0.0, 2.34389, None),  # 29: stop
        (-131.63184, 1.4, (1.882997, 40.76)),  # 30
        (48.80082, 5.81685, (1.84666, 23.78)),
        (-604.15816, 3.93674, None),
        (-68.61027, 1.85376, (1.816, 46.62)),
        (91.87822, 0.14994, None),
        (38.45136, 4.432, (1.808095, 22.76)),  # 35
        (471.29146, 2.54455, None),
        (-98.12201, 1.57966, (1.882997, 40.76)),
        (77.01058, 4.99993, None),
        (-47.95666, 2.0, (1.800999, 34.97)),
        (855.90747, 6.40869, (1.51633, 64.14)),  # 40
        (-31.49626, 0.48845, None),
        (-73.0206, 1.90641, (1.647689, 33.79)),
        (-117.83965, 3.89264, (1.639999, 60.08)),
        (-49.24783, 2.24785, None),
        (198.54428, 10.1473, (1.639999, 60.08)),  # 45
        (56.51148, 6.10415, None),
        (-513.77698, 3.28309, (1.54072, 47.23)),
        (-72.97308, 3.12464, None),
        (26485.31295, 3.07334, (1.834, 37.16)),
        (57.52585, 5.33615, (1.48749, 70.23)),  # 50
        (-76.11088, 0.2, None),
        (246.77943, 5.1205, (1.496999, 81.54)),
        (-41.99755, 2.5, (1.882997, 40.76)),
        (-98.95452, 1.18171, None),
        (70.49015, 8.22548, (1.518229, 58.9)),  # 55
        (-62.95156, 10.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.15)),
        (0.0, 11.41, None),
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
