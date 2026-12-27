"""US12591121B2/example-6: zoom lens, 23 elements, 206 to 679.001 mm, f/5.6 to 7.7. RayOptics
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
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d26, d31, d34, d38
    1: (206.0, 5.598, 5.87, 32.126, 74.374, 4.2, 2.5, 27.455, 63.738),
    2: (332.574, 5.596, None, 56.552, 49.804, 4.932, 3.043, 27.827, 62.235),
    3: (679.001, 7.702, None, 65.499, 1.0, 11.029, 12.974, 55.943, 57.946),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    35: (1.0, 1.81575e-06, -3.86294e-10, 7.26574e-12, -1.32629e-14),
}  # fmt: skip


def rows(d7, d15, d26, d31, d34, d38):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (199.65699, 5.5, (1.48749, 70.3)),  # 1
        (870.00053, 0.2, None),
        (120.8352, 10.0, (1.496997, 81.6)),
        (-6077.9017, 15.0, None),
        (140.33059, 7.1, (1.496997, 81.6)),  # 5
        (-774.66098, 2.0, (1.806099, 33.2)),
        (163.61217, d7, None),
        (225.4158, 6.0, (1.84666, 23.8)),
        (-110.15488, 1.5, (1.603, 65.4)),
        (55.84766, 1.524, None),  # 10
        (58.57424, 4.8, (1.80809, 22.7)),
        (-1240.1608, 1.2, (1.85026, 32.3)),
        (62.43379, 12.645, None),
        (-61.79699, 1.2, (1.921189, 23.9)),
        (1297.6734, d15, None),  # 15
        (106.912, 5.8, (1.496997, 81.6)),
        (-93.68419, 0.2, None),
        (126.09374, 4.2, (1.496997, 81.6)),
        (-181.31294, 0.2, None),
        (70.57798, 6.0, (1.487489, 70.4)),  # 20
        (-78.01209, 1.5, (1.903658, 31.3)),
        (234.36861, 20.531, None),
        (0.0, 10.0, None),  # 23: stop
        (-1703.351, 4.4, (1.854779, 24.8)),
        (-46.72121, 1.0, (1.65844, 50.8)),  # 25
        (45.47166, d26, None),
        (742.39834, 4.0, (1.71999, 50.2)),
        (-80.64699, 1.007, None),
        (34.04211, 4.4, (1.68893, 31.1)),
        (-118.58376, 1.0, (1.86074, 23)),  # 30
        (51.10412, d31, None),
        (90.09316, 2.0, (1.68893, 31.1)),
        (-165.2852, 1.0, (1.83481, 42.7)),
        (43.10143, d34, None),
        (-222.28646, 0.1, (1.56093, 36.6)),  # 35
        (-366.35285, 1.0, (1.816, 46.5)),
        (33.88278, 6.5, (1.64769, 33.7)),
        (-81.90306, d38, None),
        (0.0, 1.6, (1.5168, 63.8)),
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
    # From surface 38, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[37:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
