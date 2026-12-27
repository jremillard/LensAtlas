"""US8786956B2/example-3: zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.51. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d22
    1: (9.225, 3.6, 49.536, 23.155, 2.732, 3.958, 2.000777),
    2: (12.728, 3.973, None, 10.953, 6.332, 4.363, 2.00013),
    3: (17.55, 4.506, None, 2.214, 11.042, 5.191, 1.999546),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.2174e-04, -9.26923e-07, 4.5858e-09, -1.36607e-11, 2.20118e-14, -1.45367e-17),
    2: (0.0, 1.16298e-04, -4.63113e-07, -8.54057e-09, 1.15696e-10, -6.03818e-13, 1.11559e-15),
    16: (0.0, 1.81656e-04, -3.48179e-07, 6.53116e-08, -1.73296e-09, 1.46747e-11, 0.0),
}  # fmt: skip


def rows(d6, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (180.801, 2.6, (1.8086, 40.41)),  # 1
        (20.039, 7.209, None),
        (-47.678, 1.2, (1.6968, 55.48)),
        (14.607, 5.558, None),
        (29.599, 3.665, (1.90366, 31.31)),  # 5
        (414.421, d6, None),
        (16.071, 2.282, (1.51823, 58.96)),
        (-45.013, 1.5, None),
        (0.0, 6.234, None),  # 9: stop
        (-12.029, 1.4, (1.834, 37.35)),  # 10
        (-127.549, 0.3, None),
        (11.631, 0.7, (1.7725, 49.65)),
        (7.832, 5.127, (1.497, 81.61)),
        (-13.83, 0.3, None),
        (78.034, 1.5, (1.58313, 59.38)),  # 15
        (-892.044, d16, None),
        (36.655, 0.8, (1.91082, 35.25)),
        (19.197, d18, None),
        (33.893, 2.448, (1.48749, 70.45)),
        (-3128.736, 11.0, None),  # 20
        (0.0, 3.0, (1.5168, 64.2)),
        (0.0, d22, None),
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
