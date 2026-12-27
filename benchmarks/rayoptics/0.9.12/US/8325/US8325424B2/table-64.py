"""US8325424B2/table-64: zoom lens, 8 elements, 5.146 to 29.084 mm, f/3.29 to 5.64. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1464, 3.28775, 39.6477, 0.5, 13.9284, 2.0462, 5.5422, 0.516964),
    2: (12.2483, 4.20162, None, 6.6381, 5.0648, 6.3703, 6.0491, 0.483682),
    3: (29.0845, 5.63938, None, 14.1989, 1.45, 13.8354, 2.5664, 0.485579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.08559e-05, 4.56266e-08, -9.75382e-10, 6.49788e-12),
    4: (0.0, 2.90363e-04, -3.2213e-06, 1.76877e-08, -1.63471e-11),
    5: (-4.05487, 2.40019e-03, -5.4118e-05, 1.54831e-06, -1.96087e-08),
    9: (-0.325149, -2.33992e-04, -6.33264e-06, 1.49061e-06, 2.49143e-07),
    14: (0.0, -9.21462e-05, 1.85796e-05, -9.58669e-07, 1.85225e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.95375, 0.7, (2.0017, 20.6)),  # 1
        (22.80973, 2.8, (1.72916, 54.7)),
        (-69.31601, d3, None),
        (-22.01499, 0.9, (1.85976, 40.6)),
        (5.75371, 0.8686, None),  # 5
        (7.34911, 1.75, (1.94595, 18)),
        (15.39695, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.45399, 2.1, (1.8528, 39)),
        (-17.72421, 0.7, (1.84666, 23.8)),  # 10
        (3.85579, 0.65, None),
        (36.52641, 1.65, (1.883, 40.8)),
        (-13.24632, d13, None),
        (-56.84676, 1.75, (1.7725, 49.6)),
        (-11.4937, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
