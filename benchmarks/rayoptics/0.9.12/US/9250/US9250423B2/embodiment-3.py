"""US9250423B2/embodiment-3: zoom lens, 12 elements, 45.401 to 144.001 mm, f/4.16 to 5.75.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18, d20
    1: (45.4005, 4.16037, 13.4268, 4.4176, 17.4988, 1.5617, 16.5255, 0.45),
    2: (80.8562, 5.15805, 7.5308, 21.5229, 8.1418, 3.6506, 16.7265, 7.5169),
    3: (144.0012, 5.75168, 4.2732, 42.5108, 0.6596, 2.0432, 21.1207, 12.2123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.25211e-05, -8.48582e-09, -1.05629e-10, 4.12001e-13),
    16: (0.0, 1.28377e-05, -2.64327e-07, 9.90524e-09, -1.19349e-10),
}  # fmt: skip


def rows(d3, d8, d16, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.2982, 1.1, (1.834, 37.3)),  # 1
        (32.63, 4.3425, (1.48749, 70.4)),
        (-235.225, d3, None),
        (-139.2192, 0.7, (1.8061, 33.3)),
        (16.4864, 2.2197, (1.94595, 18)),  # 5
        (51.1151, 1.1363, None),
        (-61.7451, 0.7, (1.72825, 28.3)),
        (78.4439, d8, None),
        (20.6996, 3.0989, (1.80998, 40.9)),
        (-113.5913, 0.715, None),  # 10
        (13.88, 3.4855, (1.72916, 54.7)),
        (-114.7639, 1.3494, (2.001, 29.1)),
        (11.2359, 3.8569, None),
        (0.0, 1.5, None),  # 14: stop
        (22.3782, 3.349, (1.5176, 63.5)),  # 15
        (-90.3106, d16, None),
        (40.3932, 0.6, (1.7725, 49.6)),
        (17.0638, d18, None),
        (-21.417, 0.7, (1.48749, 70.4)),
        (-46.6844, d20, None),  # 20
        (-66.8239, 2.2364, (1.84666, 23.8)),
        (-27.3195, 19.0847, None),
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
