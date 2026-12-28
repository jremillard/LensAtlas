"""US10353171B2/example-1: zoom lens, 17 elements, 24.72 to 101.89 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d24, d26, d28, d30
    1: (24.72, 4.12, 41.19, 0.7, 24.2, 1.58, 12.56, 0.78, 13.52),
    2: (57.08, 4.12, 20.76, 18.51, 9.43, 2.26, 11.89, 12.42, 18.44),
    3: (101.89, 4.12, 11.99, 35.81, 2.38, 0.96, 13.18, 13.3, 26.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 7.28875e-06, -2.03079e-08, 6.78458e-11, -1.61143e-13, 1.59482e-16),
    15: (0.0, 2.25823e-05, -4.01819e-08, -1.92298e-10, 3.85842e-13, 0.0),
    24: (0.0, 4.03627e-05, 2.28646e-08, 1.7353e-10, -8.03393e-12, 0.0),
    27: (0.0, -9.10759e-06, -3.96094e-07, 1.03168e-09, 4.30404e-12, -1.28909e-13),
    28: (0.0, -1.2322e-05, -2.8815e-07, 2.01026e-09, -1.0118e-11, 1.58725e-14),
}  # fmt: skip


def rows(d5, d11, d24, d26, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (360.812, 1.8, (1.84666, 23.8)),  # 1
        (102.577, 6.64, (1.72916, 54.7)),
        (-772.618, 0.15, None),
        (54.305, 6.51, (1.72916, 54.7)),
        (145.05, d5, None),  # 5
        (195.122, 1.8, (1.76802, 49.2)),
        (15.928, 10.58, None),
        (-25.14, 0.9, (1.497, 81.5)),
        (-208.718, 0.15, None),
        (47.367, 2.32, (1.89286, 20.4)),  # 10
        (190.24, d11, None),
        (0.0, 0.5, None),  # 12: stop
        (18.368, 0.8, (1.883, 40.8)),
        (13.125, 7.95, (1.58313, 59.4)),
        (-57.788, 0.99, None),  # 15
        (-87.965, 0.8, (1.762, 40.1)),
        (16.252, 3.22, (2.00069, 25.5)),
        (34.593, 1.4, None),
        (15.903, 0.8, (2.001, 29.1)),
        (11.311, 6.81, (1.53775, 74.7)),  # 20
        (6552.763, 0.15, None),
        (39.79, 0.8, (1.85478, 24.8)),
        (19.824, 4.52, (1.58313, 59.4)),
        (-36.018, d24, None),
        (64.857, 0.8, (1.5725, 57.7)),  # 25
        (16.869, d26, None),
        (-20.265, 1.5, (1.58313, 59.4)),
        (-77.916, d28, None),
        (-98.804, 5.29, (1.883, 40.8)),
        (-34.131, d30, None),  # 30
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
