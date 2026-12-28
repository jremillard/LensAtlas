"""US12572003B2/example-5: zoom lens, 26 elements, 11.5 to 300 mm, f/2.7 to 4.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d12, d14, d20, d25, d27
    1: (11.5, 2.7, 25.56, 1.49, 6.51, 56.31, 15.71, 19.34),
    2: (58.64, 2.7, 5.36, 57.43, 5.41, 2.43, 21.73, 12.36),
    3: (300.0, 4.89, 1.05, 78.08, 11.42, 7.22, 1.02, 1.62),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (0.816505, 1.77105e-06, 1.42691e-08, -6.4644e-10, 1.02519e-11, -8.25095e-14, 3.3001e-16, -5.22438e-19),
    26: (-1.84774, -2.09515e-06, 1.81035e-09, 4.21519e-12, -5.59792e-14, 1.80787e-16, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d14, d20, d25, d27):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-252.13, 1.5, (1.755, 52.3)),  # 1
        (109.669, 0.76, None),
        (109.726, 9.74, (1.43387, 95.1)),
        (-243.203, 0.2, None),
        (262.783, 4.73, (1.43387, 95.1)),  # 5
        (-473.152, 17.92, None),
        (153.255, 6.31, (1.43387, 95.1)),
        (-434.667, 0.23, None),
        (124.421, 6.72, (1.43387, 95.1)),
        (-530.71, 0.29, None),  # 10
        (79.139, 4.33, (1.43387, 95.1)),
        (135.544, d12, None),
        (-353.175, 0.6, (1.8592, 33)),
        (24.649, d14, None),
        (-43.151, 4.04, (1.85478, 24.8)),  # 15
        (-18.453, 0.6, (1.59522, 67.7)),
        (215.047, 0.18, None),
        (52.294, 5.02, (1.6134, 44.3)),
        (-27.308, 0.6, (1.816, 46.6)),
        (179.155, d20, None),  # 20
        (-331.471, 0.5, (1.5941, 60.5)),
        (29.451, 2.17, (1.74951, 35.3)),
        (151.446, 2.32, None),
        (-40.085, 0.5, (1.59522, 67.7)),
        (139.466, d25, None),  # 25
        (57.222, 4.02, (1.72916, 54.7)),
        (-127.689, d27, None),
        (0.0, 0.29, None),  # 28: stop
        (63.811, 4.14, (1.43875, 94.9)),
        (-49.74, 0.2, None),  # 30
        (60.087, 4.86, (1.43875, 94.9)),
        (-29.821, 1.3, (1.64, 60.1)),
        (423.022, 0.2, None),
        (41.37, 1.3, (1.64, 60.1)),
        (20.883, 33.97, None),  # 35
        (72.044, 4.7, (1.43875, 94.9)),
        (-28.53, 0.2, None),
        (48.419, 4.86, (1.43875, 94.9)),
        (-26.006, 1.2, (1.6516, 58.5)),
        (-118.676, 1.04, None),  # 40
        (2087.084, 2.74, (1.673, 38.3)),
        (-38.379, 1.2, (2.001, 29.1)),
        (61.949, 2.58, None),
        (-124.665, 2.97, (1.85478, 24.8)),
        (-25.665, 1.2, (1.8592, 33)),  # 45
        (-45.233, 4.87, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 7.38, None),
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
