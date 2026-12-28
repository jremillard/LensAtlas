"""US10288856B2/example-1: zoom lens, 22 elements, 4.85 to 174.57 mm, f/1.69 to 3.96. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d18, d26, d31
    1: (4.85, 1.69, 33.24, 0.6, 56.92, 19.19, 5.71),
    2: (28.43, 3.06, 6.155, 38.33, 19.2, 7.58, 17.33),
    3: (174.57, 3.96, 1.02, 55.57, 1.95, 20.6, 4.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.08948e-05, -2.94765e-07, 2.36268e-10),
    20: (0.0, -1.81866e-05, 6.29863e-08, 0.0),
    21: (0.0, 3.83811e-05, 7.18566e-08, 0.0),
}  # fmt: skip


def rows(d10, d18, d26, d31):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (431.364, 1.46, (1.755, 52.32)),  # 1
        (68.349, 11.19, (1.43875, 94.93)),
        (-235.369, 0.1, None),
        (208.117, 1.0, (1.64, 60.08)),
        (60.516, 9.9, (1.43875, 94.93)),  # 5
        (-1774.661, 1.74, None),
        (61.514, 7.32, (1.43875, 94.93)),
        (-415.961, 0.1, None),
        (48.375, 5.46, (1.43875, 94.93)),
        (156.024, d10, None),  # 10
        (69.391, 1.0, (1.76802, 49.24)),
        (7.765, 5.32, None),
        (-11.8, 0.52, (1.497, 81.54)),
        (14.208, 3.0, (1.801, 34.97)),
        (-122.65, 1.44, None),  # 15
        (-15.435, 0.5, (1.43875, 94.93)),
        (2706.128, 2.22, (1.64, 60.08)),
        (-25.283, d18, None),
        (0.0, 1.2, None),  # 19: stop
        (20.312, 5.0, (1.497, 81.54)),  # 20
        (-46.806, 0.2, None),
        (681.141, 0.7, (1.6516, 58.55)),
        (23.127, 5.3, (1.43875, 94.93)),
        (-23.107, 0.76, None),
        (449.302, 0.6, (1.64, 60.08)),  # 25
        (23.277, d26, None),
        (20.251, 3.2, (1.43875, 94.93)),
        (-28.599, 0.5, None),
        (27.386, 3.2, (1.43875, 94.93)),
        (-21.7, 0.6, (1.72916, 54.68)),  # 30
        (55.0, d31, None),
        (48.3, 0.6, (1.72916, 54.68)),
        (7.536, 3.0, (1.51633, 64.14)),
        (-53.038, 0.68, None),
        (17.032, 0.8, (1.6779, 55.34)),  # 35
        (7.5, 2.5, (1.43875, 94.93)),
        (-103.416, 3.91, None),
        (0.0, 2.12, (1.51633, 64.14)),
        (0.0, 0.4, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
