"""US10656399B2/example-6: zoom lens, 18 elements, 4.85 to 173.47 mm, f/1.69 to 3.94. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d10, d17, d25, d28
    1: (4.85, 1.69, 33.115, 0.6, 48.3, 19.9, 6.62),
    2: (28.43, 2.98, 6.19, 32.84, 16.06, 8.14, 18.39),
    3: (173.47, 3.94, 1.025, 47.23, 1.67, 18.37, 8.16),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.16202e-05, -3.52156e-07, 7.43368e-10),
    18: (0.0, -2.27726e-05, 2.2558e-07, 0.0),
    19: (0.0, 3.84649e-05, 2.78712e-07, 0.0),
    26: (0.0, -2.89721e-05, 0.0, 0.0),
    29: (0.0, -3.38952e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d25, d28):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (385.818, 1.46, (1.788, 47.37)),  # 1
        (76.258, 10.38, (1.43875, 94.93)),
        (-217.829, 0.2, None),
        (98.941, 6.19, (1.43875, 94.93)),
        (-1648.864, 0.1, None),  # 5
        (69.961, 1.0, (1.6935, 53.21)),
        (44.871, 7.07, (1.43875, 94.93)),
        (221.583, 0.1, None),
        (38.722, 5.64, (1.43875, 94.93)),
        (177.036, d10, None),  # 10
        (378.469, 1.1, (1.7645, 49.09)),
        (7.45, 4.5, None),
        (-13.5, 0.5, (1.7725, 49.6)),
        (160.541, 0.2, None),
        (25.091, 3.0, (1.84666, 23.78)),  # 15
        (-29.311, 0.5, (1.72916, 54.68)),
        (-346.301, d17, None),
        (21.945, 3.5, (1.497, 81.54)),
        (-54.859, 1.0, None),
        (0.0, 1.0, None),  # 20: stop
        (387.318, 0.7, (1.90043, 37.37)),
        (91.656, 3.5, (1.497, 81.61)),
        (-21.82, 0.2, None),
        (180.198, 0.6, (1.7725, 49.6)),
        (24.656, d25, None),  # 25
        (19.626, 5.3, (1.43875, 94.93)),
        (-17.321, 0.6, (1.84666, 23.78)),
        (-22.368, d28, None),
        (37.289, 0.7, (1.883, 40.76)),
        (8.661, 3.39, (1.53172, 48.84)),  # 30
        (-25.317, 5.05, None),
        (0.0, 2.1, (1.51633, 64.14)),
        (0.0, 1.6, None),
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
