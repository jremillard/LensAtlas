"""US8014079B2/table-24: zoom lens, 9 elements, 4.619 to 34.581 mm, f/3.24 to 6.1. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d15, d17, d19
    1: (4.6192, 3.23511, 40.2244, 0.3, 8.8683, 3.15, 4.0014, 4.1268, 0.916646),
    2: (12.6485, 4.16381, None, 7.7109, 2.0155, 3.15, 8.337, 5.6471, 0.947604),
    3: (34.5812, 6.09975, None, 15.0, 0.3026, 1.47, 16.1836, 3.7025, 1.005872),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 8.1115e-06, 2.84868e-07, -7.06629e-09, -1.13294e-11, 2.98224e-12, -3.38291e-14),
    5: (0.0, -3.87772e-04, 1.65802e-05, -8.20777e-07, -5.66424e-08, 8.68245e-14, -9.37322e-14),
    11: (0.0, -4.72136e-04, 1.05944e-04, -1.77011e-05, 1.67716e-06, 2.85858e-11, -5.33065e-16),
    12: (0.0, 1.14793e-03, 1.03858e-04, -1.21012e-05, 1.63381e-06, 8.68837e-14, -5.3736e-16),
    16: (0.0, 5.38048e-04, -1.94053e-05, 7.05384e-07, -4.7553e-08, 0.0, 0.0),
    17: (0.0, 7.12718e-04, -2.24898e-05, -1.43207e-07, -2.2822e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.4711, 0.5, (1.84666, 23.8)),  # 1
        (12.7778, 2.7831, (1.58332, 59.1)),
        (-121.2586, d3, None),
        (1074.6777, 0.3, (1.8047, 41)),
        (4.4839, 2.2883, None),  # 5
        (-14.86, 0.3, (1.74993, 45.4)),
        (22.0231, 0.1011, None),
        (11.0967, 1.0173, (1.99537, 20.7)),
        (-582.9581, d9, None),
        (0.0, d10, None),  # 10: stop
        (5.0956, 2.2922, (1.51835, 70.3)),
        (-14.4154, 0.1, None),
        (4.4112, 0.9951, (1.61293, 37)),
        (6.4811, 0.3355, (1.99537, 20.7)),
        (3.4525, d15, None),  # 15
        (12.0886, 1.5719, (1.51835, 70.3)),
        (-86.8668, d17, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d19, None),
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
