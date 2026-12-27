"""US12222478B2/example-2: zoom lens, 18 elements, 18.562 to 136.429 mm, f/3.56 to 5.72. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d27, d32
    1: (18.562, 3.565, 39.864, 2.566, 29.462, 2.267, 9.761, 38.330844),
    2: (35.21, 4.261, None, 18.23, 16.684, 5.702, 6.327, 47.729943),
    3: (136.429, 5.725, None, 53.226, 3.112, 11.422, 0.607, 64.149409),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.49e-06, -3.19e-08, 1.01e-10, -1.8e-13),
}  # fmt: skip


def rows(d5, d13, d19, d27, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (160.0697, 2.0, (1.80518, 25.45)),  # 1
        (72.859, 6.8, (1.60311, 60.69)),
        (-2257.7964, 0.1, None),
        (65.6857, 4.95, (1.66106, 56.09)),
        (237.7039, d5, None),  # 5
        (170.0015, 0.15, (1.55389, 38.23)),
        (152.1548, 1.2, (1.8061, 40.97)),
        (14.7984, 6.03, None),
        (-50.4031, 1.0, (1.8061, 40.97)),
        (41.8265, 0.43, None),  # 10
        (28.2564, 5.33, (1.84666, 23.78)),
        (-39.959, 1.0, (1.7725, 49.62)),
        (103.3345, d13, None),
        (0.0, 0.4, None),  # 14: stop
        (66.9019, 2.93, (1.48749, 70.31)),  # 15
        (-27.8566, 0.1, None),
        (23.3529, 3.85, (1.59319, 67.9)),
        (-23.3445, 1.0, (1.7552, 27.57)),
        (172.4442, d19, None),
        (-28.4617, 1.18, (1.7725, 49.62)),  # 20
        (18.928, 3.0, (1.85026, 32.35)),
        (225.6811, 0.5, None),
        (-62.9665, 2.4, (1.7552, 27.57)),
        (-23.411, 0.43, None),
        (-55.8119, 1.0, (1.8061, 40.97)),  # 25
        (107.8898, 0.8, None),
        (0.0, d27, None),
        (259.7339, 4.03, (1.54814, 45.79)),
        (-24.9383, 0.4, None),
        (69.1496, 6.43, (1.48749, 70.31)),  # 30
        (-17.3355, 1.3, (1.90366, 31.27)),
        (-57.9246, d32, None),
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
