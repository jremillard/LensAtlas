"""US8908284B2/embodiment-5: zoom lens, 17 elements, 16.48 to 117.7 mm, f/3.6 to 5.88. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d17, d23, d26, d32, d36
    1: (16.48, 3.6, 39.65, 1.2, 24.31, 5.93, 1.13, 2.91, 6.69, 12.62, 0.482979),
    2: (52.2, 5.3, 14.67, 23.82, 6.42, 5.77, 1.3, 5.55, 4.05, 32.05, 0.471187),
    3: (117.7, 5.88, 6.62, 45.95, 0.77, 6.61, 0.46, 7.03, 2.57, 39.74, 0.407835),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -2.38371e-05, -1.55058e-08, -8.26915e-12, 0.0),
    31: (0.0, 5.74384e-06, 1.3356e-08, 4.2198e-09, -5.89399e-12),
}  # fmt: skip


def rows(d5, d13, d15, d17, d23, d26, d32, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.261, 2.0, (1.8061, 33.3)),  # 1
        (45.157, 7.22, (1.497, 81.5)),
        (209.461, 0.15, None),
        (51.577, 6.21, (1.60311, 60.6)),
        (353.164, d5, None),  # 5
        (215.87, 1.2, (1.83481, 42.7)),
        (13.858, 6.67, None),
        (-41.872, 0.9, (1.83481, 42.7)),
        (47.845, 0.32, None),
        (31.431, 4.86, (1.84666, 23.8)),  # 10
        (-33.545, 0.15, None),
        (-41.185, 0.85, (1.883, 40.8)),
        (226.151, d13, None),
        (49.049, 1.49, (1.83481, 42.7)),
        (-179.433, d15, None),  # 15
        (-57.49, 0.8, (1.8, 29.8)),
        (110.958, d17, None),
        (20.775, 3.4, (1.58313, 59.4)),
        (-151.68, 1.5, None),
        (0.0, 1.5, None),  # 20: stop
        (19.671, 0.9, (1.84666, 23.8)),
        (12.986, 4.35, (1.48749, 70.2)),
        (-55.87, d23, None),
        (131.2, 0.7, (1.90366, 31.3)),
        (11.155, 2.15, (1.84666, 23.8)),  # 25
        (29.632, d26, None),
        (20.432, 2.98, (1.57099, 50.8)),
        (-106.631, 1.44, None),
        (-18.761, 3.42, (1.68893, 31.1)),
        (-12.469, 0.93, None),  # 30
        (-10.856, 1.4, (1.85135, 40.1)),
        (-34.555, d32, None),
        (0.0, 1.21, (1.51633, 64.1)),
        (0.0, 1.1, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 35
        (0.0, d36, None),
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
