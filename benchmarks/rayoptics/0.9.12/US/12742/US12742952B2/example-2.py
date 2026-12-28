"""US12742952B2/example-2: zoom lens, 22 elements, 20 to 50 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d15, d22, d24, d27
    1: (20.0, 2.3, 49.24, 1.4, 30.73, 3.05, 25.2),
    2: (34.99, 2.3, 33.55, 34.04, 1.88, 12.18, 12.28),
    3: (50.0, 2.3, 24.89, 50.17, 2.81, 3.05, 4.35),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.4328e-06, -2.00828e-09, 1.37084e-12, -7.61401e-16, 3.2815e-19, -9.63684e-23, 1.39035e-26),
    7: (0.0, -1.71014e-06, 9.3043e-10, -2.76952e-12, 6.48482e-15, -8.84033e-18, 6.4449e-21, -1.92691e-24),
    27: (0.0, 1.83716e-06, 1.72553e-10, -1.67707e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d22, d24, d27):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2000.0, 2.6, (1.804, 46.5)),  # 1
        (32.927, 24.21, None),
        (-86.387, 1.9, (1.76385, 48.5)),
        (86.387, 2.49, None),
        (97.891, 9.73, (1.84666, 23.8)),  # 5
        (-186.432, 5.79, None),
        (121.2, 10.07, (1.59522, 67.7)),
        (-128.816, 7.5, None),
        (7866.732, 2.1, (1.84666, 23.8)),
        (57.091, 9.01, (1.43875, 94.7)),  # 10
        (338.868, 0.2, None),
        (169.06, 6.89, (1.43387, 95.1)),
        (-337.641, 0.2, None),
        (177.596, 12.93, (1.76385, 48.5)),
        (-73.703, d15, None),  # 15
        (144.358, 1.25, (1.5941, 60.5)),
        (40.136, 5.35, None),
        (-175.011, 1.25, (1.804, 46.5)),
        (42.542, 4.86, (1.84666, 23.8)),
        (283.982, 5.32, None),  # 20
        (-43.697, 1.25, (1.788, 47.4)),
        (-72.462, d22, None),
        (-123.732, 1.4, (1.497, 81.5)),
        (-3772.937, d24, None),
        (0.0, 1.0, None),  # 25: stop
        (62.367, 5.33, (1.8061, 40.9)),
        (-981.551, d27, None),
        (35.425, 8.36, (1.51633, 64.1)),
        (1902.974, 3.5, None),
        (97.02, 1.3, (2.001, 29.1)),  # 30
        (26.137, 10.6, (1.43875, 94.7)),
        (-85.247, 0.65, None),
        (100.001, 9.71, (1.89286, 20.4)),
        (-29.768, 1.3, (2.00069, 25.5)),
        (-249.566, 2.2, None),  # 35
        (96.213, 1.2, (2.00069, 25.5)),
        (25.904, 5.21, (1.48749, 70.2)),
        (54.465, 2.1, None),
        (36.08, 5.06, (1.552, 70.7)),
        (93.903, 20.0, None),  # 40
        (0.0, 2.8, (1.51633, 64.1)),
        (0.0, 27.2, None),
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
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
