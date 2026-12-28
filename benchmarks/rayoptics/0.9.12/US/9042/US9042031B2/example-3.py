"""US9042031B2/example-3: zoom lens, 13 elements, 4.61 to 52.91 mm, f/3 to 6.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (4.61, 3.0, 35.87, 0.83, 6.04, 13.19, 1.11, 4.83, 8.56, 0.496838),
    2: (28.64, 5.38, 7.71, 16.09, 1.74, 2.12, 12.18, 10.31, 3.08, 0.526574),
    3: (52.91, 6.06, 4.19, 20.87, 0.79, 0.3, 13.99, 11.49, 1.9, 0.554805),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -7.7758e-05, -5.36969e-06, 1.98554e-07, -7.94713e-09),
    16: (-0.170486, -6.91831e-05, -2.288e-06, 2.08666e-08, 0.0),
    17: (-49.2141, -5.60099e-05, 0.0, 0.0, 0.0),
    26: (0.0, -1.27581e-04, -4.76135e-08, -3.49285e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.211, 1.2, (1.84666, 23.8)),  # 1
        (18.915, 3.8, (1.48749, 70.2)),
        (61.786, 0.1, None),
        (22.255, 2.5, (1.804, 46.6)),
        (68.349, d5, None),  # 5
        (124.117, 1.1, (1.864, 40.6)),
        (6.12, 3.69, None),
        (-12.724, 0.6, (1.883, 40.8)),
        (31.914, 0.1, None),
        (19.146, 2.2, (1.92286, 18.9)),  # 10
        (-25.465, d11, None),
        (0.0, 8.3, (1.834, 37.2)),
        (0.0, 0.65, None),
        (-32.304, 0.65, (1.7725, 49.6)),
        (-71.317, d15, None),  # 15
        (9.698, 2.0, (1.55332, 71.7)),
        (-34.923, 1.05, None),
        (0.0, 1.05, None),  # 18: stop
        (11.96, 0.6, (1.84666, 23.8)),
        (7.799, 1.73, None),  # 20
        (14.439, 2.3, (1.48749, 70.2)),
        (-8.615, 0.6, (1.883, 40.8)),
        (-13.793, d23, None),
        (-26.877, 0.8, (1.60311, 60.6)),
        (14.902, d25, None),  # 25
        (16.023, 2.8, (1.48749, 70.2)),
        (-13.562, d27, None),
        (0.0, 0.3, (1.51633, 64.1)),
        (0.0, 1.6, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 30
        (0.0, d31, None),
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
