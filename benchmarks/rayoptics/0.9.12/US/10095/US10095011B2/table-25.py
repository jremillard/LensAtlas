"""US10095011B2/table-25: zoom lens, 16 elements, 16.46 to 48.83 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d29
    1: (16.46, 2.9, 42.0, 2.705, 18.415, 5.4, 37.999279),
    2: (28.0, 2.9, 26.7, 15.344, 8.171, 2.706, 50.329013),
    3: (48.83, 2.9, 16.0, 31.455, 1.949, 1.328, 63.793209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.497e-05, -2.589e-08, 2.711e-11, 6.306e-15),
    20: (0.0, -7.6e-06, -2.893e-08, -1.241e-11, -2.149e-14),
    28: (0.0, -2.06e-05, -2.998e-08, 9.527e-11, 0.0),
    29: (0.0, -1.301e-06, -1.052e-08, 1.135e-10, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (165.5, 1.8, (1.84666, 23.8)),  # 1
        (73.519, 8.462, (1.72916, 54.7)),
        (304.903, 0.2, None),
        (60.688, 5.923, (1.7725, 49.6)),
        (161.892, d5, None),  # 5
        (86.058, 0.1, (1.52972, 42.7)),
        (58.801, 1.3, (1.883, 40.8)),
        (14.57, 9.529, None),
        (-38.221, 1.1, (1.83481, 42.7)),
        (55.568, 0.409, None),  # 10
        (38.746, 4.172, (1.6727, 32.1)),
        (-36.033, 1.772, None),
        (-22.626, 1.2, (1.7725, 49.6)),
        (47.795, 3.389, (1.84666, 23.8)),
        (-59.998, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (49.468, 4.476, (1.497, 81.6)),
        (-64.113, 2.929, None),
        (33.222, 6.545, (1.59522, 67.7)),
        (-68.705, 3.78, None),  # 20
        (-22.884, 2.166, (1.883, 40.8)),
        (2043.815, d22, None),
        (52.417, 5.595, (1.497, 81.6)),
        (-33.69, 0.63, None),
        (-465.995, 1.2, (1.80518, 25.4)),  # 25
        (64.554, 6.002, (1.497, 81.6)),
        (-56.912, 0.3, None),
        (-280.996, 4.563, (1.51633, 64.1)),
        (-52.84, d29, None),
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
