"""US8004772B2/table-35: zoom lens, 6 elements, 4.983 to 23.215 mm, f/2.97 to 6.12. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.9826, 2.96523, 38.2008, 14.2459, 2.6393, 4.403, 0.908673),
    2: (11.0055, 4.88875, None, 5.5449, 11.7655, 1.9277, 0.864487),
    3: (23.2154, 6.11703, None, 0.2, 23.1698, 2.5015, 0.893748),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.11955, 9.72575e-04, 5.28421e-06, -3.33441e-06, 2.8317e-07, -9.76538e-09, 1.18913e-10),
    3: (0.0, 2.96666e-04, 4.70617e-06, -2.23721e-06, 1.71468e-07, -5.48027e-09, 6.24905e-11),
    5: (-0.221945, -3.12123e-04, 4.68008e-06, -3.33833e-06, 2.42304e-07, 0.0, 0.0),
    12: (0.0, -5.07858e-04, 1.16247e-05, -1.11086e-06, 1.55636e-07, -9.6091e-10, 0.0),
    13: (0.0, -4.92557e-04, -2.33283e-06, 7.70699e-07, 4.54566e-08, 2.00412e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.56, 1.06, (1.8528, 39)),  # 1
        (5.547, 1.504, None),
        (8.646, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.396, 2.5, (1.80359, 40.8)),  # 5
        (-115.814, 0.0, None),
        (-115.814, 0.4, (1.80518, 25.5)),
        (3.793, 0.477, None),
        (14.691, 1.144, (1.7725, 49.6)),
        (-16.773, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (79.019, 1.334, (1.60602, 57.4)),
        (-14.682, d13, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d15, None),  # 15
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
