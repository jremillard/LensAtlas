"""US8339501B2/embodiment-7: zoom lens, 16 elements, 4.635 to 106.141 mm, f/2.9 to 5.4. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d24, d28, d30
    1: (4.6352, 2.90149, 42.2938, 0.5323, 31.0706, 3.0, 8.4185, 7.4816, 0.914685),
    2: (22.0851, 3.56092, None, 24.369, 6.7854, 1.9555, 12.3842, 15.9395, 0.906593),
    3: (106.1415, 5.3991, None, 40.8201, 2.0424, 0.0, 33.8505, 7.6022, 0.877674),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    9: (0.0, 1.59193e-04, -3.8184e-06, 5.83992e-08, -5.32862e-10, 1.96699e-12, 0.0, 0.0),
    10: (-0.239582, 1.91906e-04, 2.1153e-06, -2.54312e-07, 1.07548e-08, -1.55202e-10, 0.0, 0.0),
    17: (0.0, -6.95929e-05, 5.03545e-07, -1.06117e-07, 5.80529e-09, 1.0658e-10, -1.8156e-11, 3.92363e-13),
}  # fmt: skip


def rows(d8, d14, d15, d24, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.152, 1.25, (1.90366, 31.3)),  # 1
        (48.428, 0.01, (1.56732, 42.8)),
        (48.428, 3.798, (1.497, 81.6)),
        (311.179, 0.15, None),
        (54.083, 3.651, (1.497, 81.6)),  # 5
        (934.644, 0.15, None),
        (39.317, 3.019, (1.618, 63.4)),
        (98.259, d8, None),
        (5000.0, 1.2, (1.8047, 41)),
        (7.113, 4.637, None),  # 10
        (-24.912, 0.7, (1.7725, 49.6)),
        (23.176, 0.103, None),
        (16.099, 2.112, (1.92286, 20.9)),
        (-388.783, d14, None),
        (0.0, d15, None),  # 15: stop
        (0.0, 1.2, None),
        (14.532, 1.772, (1.58332, 59.1)),
        (-54.344, 4.254, None),
        (20.88, 1.536, (1.60311, 60.7)),
        (-28.079, 0.01, (1.56732, 42.8)),  # 20
        (-28.079, 0.7, (1.8061, 33.3)),
        (14.143, 0.552, None),
        (119.277, 1.375, (1.497, 81.6)),
        (-17.018, d24, None),
        (20.05, 2.163, (1.60311, 60.7)),  # 25
        (-24.434, 0.01, (1.56732, 42.8)),
        (-24.434, 0.6, (1.71736, 29.5)),
        (-146.692, d28, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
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
