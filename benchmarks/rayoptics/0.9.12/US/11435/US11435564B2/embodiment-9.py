"""US11435564B2/embodiment-9: zoom lens, 24 elements, 25.99 to 250 mm, f/2.74 to 3.67. RayOptics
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
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d13, d20, d23, d29
    1: (25.99, 2.74, 29.65, 1.47, 56.36, 0.96, 15.24),
    2: (80.0, 2.73, 10.48, 42.27, 2.72, 18.96, 10.09),
    3: (165.41, 2.73, 5.11, 58.94, 5.35, 8.64, 1.1),
    4: (250.0, 3.67, 3.39, 63.94, 2.74, 1.0, 6.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-18.125, -2.67859e-07, 1.20912e-10, -5.25367e-14, 2.18291e-17, -4.24342e-21),
    20: (-9342.35, -1.21512e-05, 2.75369e-08, -1.49954e-10, 3.78673e-13, -4.28245e-16),
    25: (-0.334012, -2.5021e-06, 9.90164e-10, -1.32098e-12, 2.15696e-15, -1.7629e-18),
}  # fmt: skip


def rows(d13, d20, d23, d29):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-245.443, 2.8, (1.74951, 35.3)),  # 1
        (142.847, 2.55, None),
        (164.431, 4.75, (1.95906, 17.5)),
        (339.908, 10.88, None),
        (259.698, 10.96, (1.60311, 60.6)),  # 5
        (-178.143, 7.25, None),
        (-2900.252, 2.5, (1.84666, 23.8)),
        (199.483, 6.75, (1.43875, 94.7)),
        (-906.457, 0.2, None),
        (136.512, 13.25, (1.43387, 95.1)),  # 10
        (-144.424, 0.2, None),
        (70.623, 7.02, (1.59522, 67.7)),
        (142.506, d13, None),
        (157.58, 0.95, (1.755, 52.3)),
        (20.178, 7.43, None),  # 15
        (-38.43, 0.75, (1.497, 81.5)),
        (57.623, 5.72, (1.8, 29.8)),
        (-32.033, 1.81, None),
        (-25.142, 1.0, (1.76385, 48.5)),
        (-601.105, d20, None),  # 20
        (-69.634, 5.98, (1.8081, 22.8)),
        (-33.219, 1.0, (1.90525, 35)),
        (-156.846, d23, None),
        (0.0, 0.89, None),  # 24: stop
        (75.279, 7.04, (1.59522, 67.7)),  # 25
        (-62.309, 0.18, None),
        (1112.878, 1.1, (1.85478, 24.8)),
        (121.863, 3.65, (1.48749, 70.2)),
        (-314.21, d29, None),
        (55.133, 1.2, (2.001, 29.1)),  # 30
        (39.897, 1.56, None),
        (41.988, 6.67, (1.48749, 70.2)),
        (-338.273, 42.86, None),
        (-1463.511, 7.89, (1.43875, 94.7)),
        (-41.635, 0.72, None),  # 35
        (263.568, 9.83, (1.8081, 22.8)),
        (-28.879, 0.9, (1.95375, 32.3)),
        (530.108, 0.17, None),
        (58.815, 8.93, (1.48749, 70.2)),
        (-35.579, 1.0, (2.001, 29.1)),  # 40
        (54.993, 1.32, None),
        (46.746, 7.9, (1.64769, 33.8)),
        (-98.965, 43.97, None),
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
