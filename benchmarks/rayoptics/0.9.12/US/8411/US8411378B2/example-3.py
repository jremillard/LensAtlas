"""US8411378B2/example-3: zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.74. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16
    1: (6.06, 1.85, 39.64, 32.34, 5.92, 3.51),
    2: (8.51, 2.06, None, 19.38, 8.24, 4.46),
    3: (11.9, 2.39, None, 11.01, 12.98, 5.01),
    4: (16.7, 2.77, None, 3.77, 18.23, 7.46),
    5: (23.5, 3.74, None, 2.35, 32.78, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.30751e-05, -4.90264e-07, 2.49616e-09, -5.98519e-12),
    2: (-0.866, 6.88861e-05, -1.04386e-07, 0.0, 0.0),
    6: (-3.859, -2.73265e-05, -1.72763e-06, 0.0, 0.0),
    7: (0.0, -2.68318e-05, -1.58231e-06, 0.0, 0.0),
    13: (0.0, 3.5192e-05, 6.27719e-07, 0.0, 0.0),
    17: (0.0, -6.43919e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-282.325, 1.2, (1.85135, 40.1)),  # 1
        (10.755, 5.86, None),
        (22.023, 1.97, (1.94595, 17.98)),
        (43.142, d4, None),
        (0.0, 0.34, None),  # 5: stop
        (25.472, 1.94, (1.7432, 49.34)),
        (-61.633, 0.1, None),
        (8.004, 2.6, (1.816, 46.62)),
        (13.838, 0.72, (1.76182, 26.52)),
        (6.145, 2.1, None),  # 10
        (-100.0, 0.7, (1.69895, 30.13)),
        (13.741, 2.5, (1.51633, 64.14)),
        (-17.837, d13, None),
        (28.33, 2.9, (1.72916, 54.68)),
        (-18.314, 0.7, (1.7552, 27.51)),  # 15
        (-77.317, d16, None),
        (25.78, 1.5, (1.58313, 59.38)),
        (69.992, 1.0, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.67, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
