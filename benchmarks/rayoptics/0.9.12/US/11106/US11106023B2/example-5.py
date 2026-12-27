"""US11106023B2/example-5: zoom lens, 14 elements, 24.71 to 67.86 mm, f/4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d26
    1: (24.71, 4.0, 43.3, 2.0, 24.595, 4.555, 6.007, 18.04),
    2: (46.3, 4.16, None, 16.993, 8.932, 7.16, 3.402, 31.781),
    3: (67.86, 4.0, None, 31.289, 3.628, 9.062, 1.5, 39.888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.94041e-06, -1.27348e-08, 2.13014e-11, -1.37676e-14),
    5: (-1.0, 2.59781e-05, 6.01951e-08, -1.23842e-10, 2.09998e-13),
    11: (0.0, -1.43227e-05, 1.69157e-08, -3.97283e-10, 1.27743e-12),
    22: (0.0, 1.66914e-05, -1.21729e-08, -1.24851e-12, 9.57183e-15),
}  # fmt: skip


def rows(d3, d9, d18, d22, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.28661, 2.2, (1.94595, 18)),  # 1
        (55.12139, 7.465, (1.83481, 42.7)),
        (416.58751, d3, None),
        (600.0, 2.0, (1.7433, 49.3)),
        (14.79065, 9.268, None),  # 5
        (-80.0, 1.5, (1.49782, 82.6)),
        (112.11004, 0.15, None),
        (35.97822, 3.589, (2.00069, 25.5)),
        (115.26124, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (22.34807, 3.756, (1.61881, 63.9)),
        (215.30357, 4.534, None),
        (116.19602, 4.736, (1.618, 63.3)),
        (-16.99559, 1.0, (1.61266, 44.5)),
        (-42.70583, 0.15, None),  # 15
        (-3080.1083, 1.0, (1.83481, 42.7)),
        (14.42589, 4.664, (1.49782, 82.6)),
        (-73.51276, d18, None),
        (-32.33307, 1.0, (1.801, 34.9)),
        (-94.44385, 0.415, None),  # 20
        (34.51492, 5.5, (1.6935, 53.2)),
        (-39.28206, d22, None),
        (-146.73735, 1.5, (1.59319, 67.9)),
        (27.39699, 2.426, None),
        (58.23961, 2.594, (1.69895, 30.1)),  # 25
        (100.0, d26, None),
        (0.0, 1.5, (1.5168, 64.1)),
        (0.0, 0.1, None),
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
    # From surface 26, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
