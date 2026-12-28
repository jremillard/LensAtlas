"""US11921268B2/example-6: zoom lens, 25 elements, 22 to 49.02 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d15, d20, d23, d26, d32
    1: (22.0, 2.22, 44.52, 1.0, 0.91, 22.61, 15.83, 26.97),
    2: (31.57, 2.22, 34.42, 26.0, 3.91, 7.95, 12.61, 16.86),
    3: (49.02, 2.22, 23.81, 51.0, 6.91, 3.45, 2.75, 3.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.75456e-06, -7.88537e-10, 3.58279e-13, -1.05495e-16, 1.38342e-20),
    9: (0.0, -1.23102e-06, 1.86865e-10, -4.43859e-14, 5.8997e-18, 0.0),
    28: (0.0, -9.9688e-07, 9.97349e-11, -2.75009e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d20, d23, d26, d32):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (423.225, 2.8, (1.816, 46.6)),  # 1
        (41.87, 12.67, None),
        (110.472, 2.0, (1.6968, 55.5)),
        (55.236, 17.78, None),
        (-73.557, 1.7, (1.51742, 52.4)),  # 5
        (180.662, 2.84, None),
        (149.86, 8.39, (1.85478, 24.8)),
        (-286.429, 2.5, None),
        (102.682, 14.09, (1.53775, 74.7)),
        (-121.491, 5.48, None),  # 10
        (103.826, 2.0, (1.85478, 24.8)),
        (56.784, 16.1, (1.43875, 94.7)),
        (-354.881, 0.2, None),
        (250.06, 13.05, (1.43875, 94.7)),
        (-77.084, d15, None),  # 15
        (-418.447, 1.2, (1.883, 40.8)),
        (46.298, 4.64, None),
        (-773.227, 1.0, (1.59282, 68.6)),
        (56.293, 3.0, (1.72825, 28.5)),
        (113.664, d20, None),  # 20
        (66.079, 3.92, (2.00069, 25.5)),
        (1880.425, 1.1, (1.89286, 20.4)),
        (128.428, d23, None),
        (-189.206, 1.1, (1.713, 53.9)),
        (66.107, 2.44, (1.95375, 32.3)),  # 25
        (100.078, d26, None),
        (0.0, 1.5, None),  # 27: stop
        (68.673, 4.42, (1.76385, 48.5)),
        (-6709.012, 0.2, None),
        (136.024, 7.36, (1.6727, 32.1)),  # 30
        (-75.191, 1.1, (1.95375, 32.3)),
        (-1385.262, d32, None),
        (37.707, 7.87, (1.43875, 94.7)),
        (-460.667, 0.2, None),
        (66.204, 1.1, (1.90525, 35)),  # 35
        (24.901, 10.96, (1.53775, 74.7)),
        (-469.207, 0.1, None),
        (39.956, 9.76, (1.85896, 22.7)),
        (-41.264, 1.1, (1.85478, 24.8)),
        (28.108, 7.04, None),  # 40
        (92.241, 8.07, (1.43875, 94.7)),
        (-26.102, 1.1, (1.90525, 35)),
        (-62.117, 41.95, None),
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
