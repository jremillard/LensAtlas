"""US12742952B2/example-5: zoom lens, 22 elements, 45 to 131 mm, f/2.3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d14, d21, d23, d26
    1: (45.0, 2.3, 27.27, 4.23, 40.95, 3.42, 19.58),
    2: (85.0, 2.3, 15.27, 40.23, 7.56, 10.41, 9.98),
    3: (131.0, 2.3, 10.04, 59.21, 4.59, 2.88, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, 1.31931e-06, -1.58495e-11, -3.48044e-14),
}  # fmt: skip


def rows(d14, d21, d23, d26):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 6.08, (1.58313, 59.4)),  # 1
        (-252.578, 0.2, None),
        (-1373.552, 2.9, (1.64, 60.1)),
        (134.783, 27.92, None),
        (-122.271, 2.3, (1.64, 60.1)),  # 5
        (122.968, 4.78, (1.84666, 23.8)),
        (301.282, 3.89, None),
        (475.195, 8.59, (1.497, 81.5)),
        (-117.444, 0.3, None),
        (185.531, 2.3, (1.84666, 23.8)),  # 10
        (82.989, 12.19, (1.497, 81.5)),
        (-213.462, 0.2, None),
        (78.1, 8.49, (1.72916, 54.7)),
        (352.078, d14, None),
        (767.929, 1.3, (1.53775, 74.7)),  # 15
        (42.423, 4.77, None),
        (-526.368, 1.2, (1.6134, 44.3)),
        (47.303, 3.84, (1.84666, 23.8)),
        (132.805, 4.98, None),
        (-58.327, 1.3, (1.6968, 55.5)),  # 20
        (-210.627, d21, None),
        (-75.234, 1.4, (1.43875, 94.7)),
        (842.023, d23, None),
        (0.0, 3.77, None),  # 24: stop
        (74.284, 5.74, (1.90525, 35)),  # 25
        (-485.693, d26, None),
        (55.529, 7.18, (1.72916, 54.7)),
        (-807.003, 0.67, None),
        (119.77, 2.0, (1.85478, 24.8)),
        (30.269, 12.09, (1.43875, 94.7)),  # 30
        (-137.18, 6.24, None),
        (386.578, 9.05, (1.60311, 60.6)),
        (-36.786, 1.5, (1.85025, 30.1)),
        (-146.068, 0.56, None),
        (100.272, 9.04, (1.89286, 20.4)),  # 35
        (-34.502, 1.4, (1.85025, 30.1)),
        (41.026, 8.3, None),
        (107.432, 2.58, (1.83481, 42.7)),
        (2158.27, 20.0, None),
        (0.0, 2.8, (1.51633, 64.1)),  # 40
        (0.0, 30.0, None),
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
    # From surface 39, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[38:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
