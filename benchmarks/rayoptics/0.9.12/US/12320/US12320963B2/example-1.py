"""US12320963B2/example-1: zoom lens, 17 elements, 11.33 to 23.3 mm, f/4.08 to 4.12. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d26, d28, d30, d32
    1: (11.33, 4.08, 59.63, 31.08, 1.4, 10.82, 0.8, 13.63),
    2: (17.56, 4.08, None, 13.08, 2.76, 9.46, 8.28, 16.01),
    3: (23.3, 4.12, None, 6.86, 3.05, 9.16, 19.88, 14.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.52315e-05, -2.85004e-07, 8.08696e-10, -1.6237e-12, 2.19074e-15, -1.39196e-18),
    4: (-0.700172, 8.26202e-05, -2.3613e-07, -1.14795e-10, 2.29302e-12, -5.42273e-15, 3.67687e-18),
    25: (0.0, -4.19009e-05, -1.88923e-07, 2.54663e-09, -2.45675e-11, 1.85699e-13, 0.0),
    26: (0.0, -3.92596e-06, -2.00765e-07, 4.34769e-09, -4.17031e-11, 2.70334e-13, 0.0),
    30: (0.0, 3.55737e-05, 8.04633e-08, -5.06048e-11, -1.92129e-12, 1.00728e-14, 0.0),
}  # fmt: skip


def rows(d10, d26, d28, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.172, 2.1, (1.76385, 48.5)),  # 1
        (22.116, 5.35, None),
        (43.332, 2.6, (1.58313, 59.4)),
        (20.04, 7.86, None),
        (46.62, 1.3, (1.497, 81.5)),  # 5
        (20.811, 8.63, None),
        (-72.638, 1.2, (1.43875, 94.7)),
        (28.416, 3.02, None),
        (31.708, 4.25, (1.72047, 34.7)),
        (299.251, d10, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (20.518, 0.9, (1.90043, 37.4)),
        (14.081, 5.42, (1.51633, 64.1)),
        (-41.681, 1.39, None),
        (-45.264, 0.7, (1.79952, 42.2)),  # 15
        (17.644, 2.65, (2.00069, 25.5)),
        (53.947, 1.0, None),
        (0.0, 1.25, None),
        (18.253, 0.8, (1.95375, 32.3)),
        (12.998, 7.21, (1.497, 81.5)),  # 20
        (-21.295, 0.8, (1.72916, 54.7)),
        (45.323, 0.15, None),
        (19.97, 5.19, (1.43875, 94.7)),
        (-54.434, 0.15, None),
        (29.74, 4.95, (1.497, 81.5)),  # 25
        (-37.767, d26, None),
        (50.182, 0.75, (1.72916, 54.7)),
        (26.486, d28, None),
        (-18.815, 1.5, (1.854, 40.4)),
        (-37.763, d30, None),  # 30
        (-568.191, 6.05, (1.497, 81.5)),
        (-38.524, d32, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
