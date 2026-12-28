"""US12411324B2/example-1: zoom lens, 17 elements, 10.3 to 19.4 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d16, d28
    1: (10.3, 4.12, 62.03, 17.8, 1.3, 2.64, 5.26),
    2: (14.9, 4.12, 54.38, 7.34, 1.48, 2.46, 15.05),
    3: (19.4, 4.12, 48.12, 2.0, 1.5, 2.44, 24.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 8.54297e-06, -8.01798e-09, 1.13131e-11, -8.67813e-15, 4.66323e-18),
    5: (0.0, 8.35841e-05, -3.26135e-07, 5.57011e-10, 4.18922e-15, 0.0),
    6: (-1.40479, 1.30666e-04, -2.26421e-07, -1.41303e-09, 7.47871e-12, 0.0),
    28: (0.0, 3.33336e-05, 4.06563e-08, -2.92759e-10, 1.68963e-13, 0.0),
}  # fmt: skip


def rows(d9, d10, d16, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.099, 3.5, (1.7725, 49.6)),  # 1
        (24.246, 8.52, None),
        (34.584, 2.3, (1.95375, 32.3)),
        (17.382, 8.52, None),
        (200.682, 2.3, (1.58313, 59.4)),  # 5
        (20.705, 10.73, None),
        (-101.447, 1.2, (1.497, 81.5)),
        (18.222, 4.62, (1.738, 32.3)),
        (478.584, d9, None),
        (0.0, d10, None),  # 10: stop
        (23.744, 1.0, (1.92286, 18.9)),
        (10.96, 6.27, (1.79952, 42.2)),
        (673.725, 0.84, None),
        (-42.651, 1.0, (1.90043, 37.4)),
        (13.238, 5.04, (1.89286, 20.4)),  # 15
        (-61.427, d16, None),
        (25.139, 1.2, (2.001, 29.1)),
        (14.087, 4.82, (1.497, 81.5)),
        (19447.656, 0.15, None),
        (22.378, 6.5, (1.497, 81.5)),  # 20
        (-22.245, 0.2, None),
        (-49.519, 1.1, (1.90043, 37.4)),
        (46.1, 0.2, None),
        (21.126, 1.5, (2.001, 29.1)),
        (13.367, 7.91, (1.497, 81.5)),  # 25
        (-66.503, 1.4, None),
        (-27.449, 1.5, (1.854, 40.4)),
        (-60.322, d28, None),
        (-133.157, 4.74, (1.51633, 64.1)),
        (-40.481, 15.09, None),  # 30
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
