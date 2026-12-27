"""US8934177B2/embodiment-6: zoom lens, 13 elements, 14.42 to 67.901 mm, f/3.61 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (14.42, 3.60557, 39.6323, 1.0021, 29.6067, 3.1, 6.7022, 15.860854),
    2: (31.2903, 5.15055, None, 8.9196, 14.2141, 5.5162, 11.7609, 15.86097),
    3: (67.9014, 5.76932, None, 16.8303, 2.1493, 10.2222, 11.2093, 15.860288),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.411e-06, 0.0),
    16: (0.0, 1.66788e-04, 0.0),
    17: (0.0, -2.11534e-05, -1.76564e-07),
    23: (0.0, -3.23969e-05, -1.60747e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.9582, 1.3, (1.84666, 23.8)),  # 1
        (22.4962, 8.7237, (1.72916, 54.7)),
        (363.4877, 0.1742, (1.5134, 52.9)),
        (672.0602, d4, None),
        (309.5152, 1.15, (1.91082, 35.2)),  # 5
        (11.7952, 5.3791, None),
        (-38.8612, 0.85, (1.6968, 55.5)),
        (37.1355, 0.15, None),
        (21.5901, 2.412, (1.94595, 18)),
        (74.5386, d10, None),  # 10
        (0.0, 1.5, None),  # 11: stop
        (10.0636, 2.5067, (1.71736, 29.5)),
        (11.6522, 0.15, None),
        (9.9583, 0.5, (1.90366, 31.3)),
        (6.5525, 3.5046, (1.5067, 70.5)),  # 15
        (79.6979, 2.2332, None),
        (40.3677, 2.638, (1.587, 59.6)),
        (-12.5075, 0.5, (1.8061, 33.3)),
        (-20.343, d19, None),
        (39.9896, 0.6, (1.8045, 39.6)),  # 20
        (11.1016, d21, None),
        (63.17, 3.4558, (1.5067, 70.5)),
        (-58.1445, d23, None),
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
