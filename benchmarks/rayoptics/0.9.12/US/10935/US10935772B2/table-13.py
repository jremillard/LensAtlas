"""US10935772B2/table-13: zoom lens, 19 elements, 25.752 to 101.851 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d28, d30, d32
    1: (25.752, 4.123, 41.307, 1.0, 25.849, 4.201, 0.997, 9.581, 36.681),
    2: (51.482, 4.108, None, 17.096, 6.747, 2.583, 5.217, 13.836, 43.834),
    3: (101.851, 4.12, None, 42.593, 1.0, 1.0, 1.003, 20.242, 65.971),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.2837e-05, -2.1442e-08, 5.5949e-11, -1.1996e-13, 1.5377e-16),
    12: (0.0, -8.7531e-06, 8.6202e-08, -3.3258e-10, 5.1244e-13, -9.3573e-16),
    13: (0.0, -9.7742e-06, 7.6139e-08, -3.025e-10, 3.5047e-13, 0.0),
    21: (0.0, -5.5002e-06, -1.6789e-08, 8.741e-11, -3.4776e-13, 7.7049e-16),
    27: (0.0, -3.5514e-06, 2.9946e-08, 3.3719e-10, -1.8317e-12, 1.282e-14),
    28: (0.0, 7.9983e-06, -1.0254e-09, 7.7608e-10, -5.3802e-12, 2.7034e-14),
    29: (0.0, -1.2178e-05, 1.5756e-07, -1.0359e-09, 2.8436e-12, 0.0),
    30: (0.0, -1.5518e-05, 1.5764e-07, -1.0926e-09, 2.8672e-12, 2.0668e-15),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30, d32):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (323.7548, 1.2, (1.92119, 23.96)),  # 1
        (162.8221, 5.378, (1.59282, 68.62)),
        (-416.6201, 0.2, None),
        (52.5783, 6.103, (1.59282, 68.62)),
        (117.8837, d5, None),  # 5
        (205.3924, 0.3, (1.5146, 49.96)),
        (92.8554, 1.0, (1.72916, 54.67)),
        (16.2034, 9.149, None),
        (-33.2034, 0.8, (1.497, 81.61)),
        (23.5127, 7.798, (1.72047, 34.71)),  # 10
        (-53.7846, 2.177, None),
        (-24.1046, 1.0, (1.85135, 40.1)),
        (-39.5928, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (33.5262, 0.8, (2.001, 29.13)),  # 15
        (22.1705, 7.146, (1.59282, 68.62)),
        (-24.7861, 0.8, (1.8061, 40.73)),
        (-1553.7806, 0.2, None),
        (45.5555, 3.337, (1.94595, 17.98)),
        (-11420.0602, d20, None),  # 20
        (73.0633, 5.117, (1.59282, 68.62)),
        (-34.4056, 0.8, (1.94595, 17.98)),
        (-44.4387, 0.2, None),
        (-252.4796, 0.8, (2.001, 29.13)),
        (21.7316, 3.716, (1.59282, 68.62)),  # 25
        (44.7795, 0.2, None),
        (32.9204, 6.239, (1.82098, 42.5)),
        (-56.3856, d28, None),
        (-177.3325, 1.0, (1.59201, 67.02)),
        (29.2491, d30, None),  # 30
        (-331.6955, 2.594, (1.8707, 40.73)),
        (-82.1148, d32, None),
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
