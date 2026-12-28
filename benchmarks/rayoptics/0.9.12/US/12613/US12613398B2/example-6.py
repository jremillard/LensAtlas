"""US12613398B2/example-6: zoom lens, 26 elements, 100 to 800 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d15, d20, d24, d27
    1: (100.0, 4.0, 8.42, 1.68, 7.73, 20.31, 37.57),
    2: (280.0, 4.0, 3.03, 28.96, 5.72, 1.85, 30.76),
    3: (800.0, 8.0, 1.06, 40.86, 0.92, 24.76, 0.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 1.11472e-06, -1.32082e-10, -3.70035e-13, 5.52728e-16),
}  # fmt: skip


def rows(d15, d20, d24, d27):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (179.668, 12.39, (1.48749, 70.2)),  # 1
        (-778.428, 0.71, None),
        (112.119, 10.13, (1.43387, 95.1)),
        (309.328, 29.71, None),
        (116.822, 3.0, (1.64, 60.1)),  # 5
        (50.897, 14.67, (1.43875, 94.7)),
        (750.315, 5.85, None),
        (-184.621, 3.0, (1.83481, 42.7)),
        (251.489, 6.9, None),
        (124.978, 8.08, (1.43387, 95.1)),  # 10
        (-173.443, 0.71, None),
        (65.734, 7.25, (1.43387, 95.1)),
        (728.96, 1.42, None),
        (132.367, 3.0, (1.6516, 58.5)),
        (66.176, d15, None),  # 15
        (81.76, 1.3, (1.43387, 95.1)),
        (22.869, 4.16, None),
        (397.077, 4.06, (1.673, 38.3)),
        (-35.825, 1.3, (1.618, 63.3)),
        (35.055, d20, None),  # 20
        (27.958, 2.9, (1.6134, 44.3)),
        (83.901, 1.81, None),
        (-59.221, 1.2, (1.72916, 54.7)),
        (212.915, d24, None),
        (-46.105, 1.3, (1.717, 47.9)),  # 25
        (41.071, 3.31, (1.84666, 23.8)),
        (186.618, d27, None),
        (48.996, 7.38, (1.59522, 67.7)),
        (-123.195, 0.1, None),
        (112.882, 6.1, (1.43875, 94.7)),  # 30
        (-68.034, 0.52, None),
        (0.0, 0.5, None),  # 32: stop
        (71.787, 7.82, (1.43875, 94.7)),
        (-35.098, 1.3, (1.8061, 40.9)),
        (157.78, 24.56, None),  # 35
        (20.806, 7.72, (1.48749, 70.2)),
        (-44.03, 1.64, None),
        (-31.081, 1.3, (1.6516, 58.5)),
        (27.129, 5.99, (1.50137, 56.4)),
        (-27.643, 0.1, None),  # 40
        (-101.334, 1.3, (1.95375, 32.3)),
        (15.069, 8.82, (1.56732, 42.8)),
        (-24.142, 1.38, None),
        (-19.445, 1.3, (1.883, 40.8)),
        (19.433, 5.85, (1.84666, 23.8)),  # 45
        (-43.915, 51.01, None),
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
