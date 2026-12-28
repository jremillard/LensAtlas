"""US8675278B2/embodiment-4: zoom lens, 11 elements, 4.55 to 81 mm, f/3.6 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (4.55, 3.6, 43.9, 0.411, 16.092, 6.054, 3.621, 0.59328),
    2: (19.0, 5.0, 11.4, 15.525, 5.568, 9.728, 8.974, 0.596906),
    3: (81.0, 6.0, 2.9, 27.677, 0.9, 18.899, 2.381, 0.605283),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 6.047e-05, -3.864e-06, 2.593e-08, 0.0),
    11: (0.0, -2.791e-04, -3.907e-05, 2.124e-06, -3.542e-08),
    12: (0.0, -1.49e-04, -4.416e-05, 2.706e-06, -5.9e-08),
    14: (-1.0, -2.402e-06, 6.571e-06, 1.235e-06, -1.932e-07),
    15: (0.0, 2.516e-04, 2.655e-05, -2.084e-06, 0.0),
    19: (0.0, -2.113e-04, 4.6e-05, -3.84e-06, 8.524e-08),
    20: (0.0, 2.789e-03, -1.753e-04, 1.696e-06, 6.986e-08),
    21: (0.0, 2.649e-03, -1.939e-04, 4.541e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.694, 0.9, (2.00069, 25.5)),  # 1
        (25.793, 0.19, None),
        (26.182, 3.385, (1.4586, 90.2)),
        (-497.744, 0.1, None),
        (27.942, 2.258, (1.59282, 68.6)),  # 5
        (104.78, d6, None),
        (46.389, 0.7, (1.85135, 40.1)),
        (5.509, 2.609, None),
        (-18.124, 0.7, (1.755, 52.3)),
        (12.195, 0.1, None),  # 10
        (9.172, 1.447, (2.00272, 19.3)),
        (34.882, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (5.498, 2.13, (1.497, 81.6)),
        (-14.126, 0.1, None),  # 15
        (5.493, 0.943, (1.5168, 64.2)),
        (6.501, 0.5, (2.00069, 25.5)),
        (3.992, d18, None),
        (13.349, 2.402, (1.54358, 55.7)),
        (-11.443, 0.1, None),  # 20
        (-13.724, 0.7, (1.60641, 27.2)),
        (412.266, d22, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
