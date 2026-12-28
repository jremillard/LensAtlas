"""US8514496B2/table-25: zoom lens, 14 elements, 18.6 to 134.9 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.6, 3.6, 38.35, 2.352, 18.957, 6.732, 37.863507),
    2: (69.88, 5.27, 11.17, 32.8, 6.6, 2.542, 62.710412),
    3: (134.9, 5.8, 5.87, 44.886, 1.94, 2.0, 72.35342),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.07e-05, -9.139e-08, 2.722e-10, -2.337e-13),
    26: (0.0, 6.65e-05, 2.357e-07, 9.755e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (140.454, 1.8, (1.84666, 23.8)),  # 1
        (62.395, 7.624, (1.5168, 64.2)),
        (-437.153, 0.15, None),
        (51.428, 4.924, (1.7725, 49.6)),
        (152.593, d5, None),  # 5
        (446.39, 0.2, (1.52972, 42.7)),
        (128.3, 1.25, (1.83481, 42.7)),
        (12.714, 5.616, None),
        (-37.804, 1.416, (1.83481, 42.7)),
        (49.0, 0.601, None),  # 10
        (30.357, 3.685, (1.84666, 23.8)),
        (-28.149, 0.684, None),
        (-19.151, 1.25, (1.7725, 49.6)),
        (-131.493, d14, None),
        (0.0, 0.7, None),  # 15: stop
        (47.691, 2.284, (1.48749, 70.4)),
        (-75.61, 0.5, None),
        (24.055, 3.33, (1.48749, 70.4)),
        (-161.464, 1.284, None),
        (-39.241, 1.3, (1.70154, 41.2)),  # 20
        (251.043, d21, None),
        (18.272, 4.863, (1.497, 81.6)),
        (-36.84, 1.633, None),
        (-85.19, 1.458, (1.8044, 39.6)),
        (17.028, 4.41, (1.58913, 61.2)),  # 25
        (-176.992, d26, None),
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
