"""US8767313B2/embodiment-2: zoom lens, 26 elements, 8.2 to 164 mm, f/1.8 to 2.73. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d18, d27, d30
    1: (8.2, 1.8, 33.85, 0.48, 54.27, 4.4),
    2: (41.0, 1.8, 7.64, 38.9, 10.56, 9.7),
    3: (164.0, 2.73, 1.92, 51.52, 6.99, 0.64),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    19: (-375.315, -1.08113e-05, 1.78952e-05, -1.57636e-06, 1.17707e-07, 4.36413e-10, -7.93453e-10, 7.3462e-11, -5.9729e-12, 3.34942e-13, -7.26165e-15),
}  # fmt: skip


def rows(d18, d27, d30):
    """Surfaces 1 to 51: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-581.56, 3.6, (1.816, 46.6)),  # 1
        (114.534, 1.69, None),
        (135.266, 8.7, (1.7552, 27.5)),
        (-9473.376, 6.39, None),
        (-143.32, 3.3, (1.6968, 55.5)),  # 5
        (923.266, 1.98, None),
        (1350.079, 8.9, (1.59522, 67.7)),
        (-127.326, 0.18, None),
        (-1033.545, 3.2, (1.80518, 25.4)),
        (127.753, 0.41, None),  # 10
        (131.742, 12.01, (1.497, 81.5)),
        (-166.683, 11.46, None),
        (126.967, 9.3, (1.43387, 95.1)),
        (-408.403, 0.2, None),
        (93.759, 9.67, (1.497, 81.5)),  # 15
        (-1154.478, 0.2, None),
        (60.47, 6.73, (1.5924, 68.3)),
        (119.776, d18, None),
        (315.54, 1.0, (1.883, 40.8)),
        (16.281, 5.93, None),  # 20
        (-95.591, 6.59, (1.80518, 25.4)),
        (-15.769, 1.0, (1.755, 52.3)),
        (28.928, 0.68, None),
        (23.559, 5.61, (1.60342, 38)),
        (-38.858, 0.88, None),  # 25
        (-22.675, 1.0, (1.83481, 42.7)),
        (-68.101, d27, None),
        (-28.182, 1.0, (1.7432, 49.3)),
        (45.162, 2.8, (1.84666, 23.8)),
        (-2439.799, d30, None),  # 30
        (0.0, 1.3, None),  # 31: stop
        (325.852, 4.88, (1.65844, 50.9)),
        (-37.961, 0.15, None),
        (89.242, 3.2, (1.51823, 58.9)),
        (-216.254, 0.15, None),  # 35
        (52.135, 7.0, (1.51633, 64.1)),
        (-36.253, 1.8, (1.834, 37.2)),
        (295.41, 35.2, None),
        (72.117, 5.88, (1.48749, 70.2)),
        (-46.317, 1.67, None),  # 40
        (-105.708, 1.8, (1.83481, 42.7)),
        (24.494, 8.0, (1.51742, 52.4)),
        (-49.178, 0.5, None),
        (260.406, 6.93, (1.48749, 70.2)),
        (-36.96, 1.8, (1.834, 37.2)),  # 45
        (-175.06, 0.18, None),
        (27.628, 4.9, (1.51633, 64.1)),
        (134.571, 4.5, None),
        (0.0, 30.0, (1.60342, 38)),
        (0.0, 16.2, (1.51633, 64.2)),  # 50
        (0.0, 9.0, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
