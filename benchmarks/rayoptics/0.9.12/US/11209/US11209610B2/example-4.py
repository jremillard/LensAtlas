"""US11209610B2/example-4: zoom lens, 20 elements, 102.61 to 197.02 mm, f/5.77 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18
    1: (102.61, 5.77, 14.5, 1.25, 22.56, 17.3),
    2: (153.92, 5.77, None, 16.98, 11.25, 12.89),
    3: (197.02, 5.76, None, 23.86, 1.74, 15.51),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    32: (0.0, -1.1374505e-05, -5.3177421e-07, 2.5562654e-07, -1.5695954e-08, -8.6542474e-09, 1.2334817e-09, 7.4912512e-11, -1.9856826e-11, 1.5462272e-13, 1.184446e-13, -3.632955e-15, -2.570925e-16, 1.0780166e-17),
    33: (0.0, -5.9624883e-06, 3.4460028e-07, -1.9099543e-07, 5.4244845e-08, -4.5006268e-09, -8.4372668e-10, 1.4844294e-10, 1.0739126e-12, -1.2221898e-12, 3.0158077e-14, 3.7417264e-15, -1.207667e-16, -2.4867825e-18),
}  # fmt: skip


def rows(d5, d13, d18):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (150.3131, 1.5, (1.801, 34.97)),  # 1
        (62.0914, 7.9345, (1.48749, 70.24)),
        (-220.8321, 0.1, None),
        (50.8181, 6.3705, (1.43875, 94.66)),
        (438.6627, d5, None),  # 5
        (126.611, 5.6377, (1.801, 34.97)),
        (-57.366, 1.11, (1.58144, 40.75)),
        (25.2403, 6.1079, None),
        (-109.6474, 1.01, (1.48749, 70.24)),
        (30.811, 3.7652, (1.84666, 23.78)),  # 10
        (113.9895, 4.0659, None),
        (-28.4955, 0.8299, (1.59551, 39.24)),
        (-125.5096, d13, None),
        (-438.7696, 2.2499, (1.92286, 18.9)),
        (-71.9254, 0.1926, None),  # 15
        (133.305, 3.16, (1.603, 65.44)),
        (-63.6204, 0.7499, (1.95906, 17.47)),
        (-438.5035, d18, None),
        (0.0, 0.1999, None),  # 19: stop
        (20.0112, 5.9999, (1.43875, 94.66)),  # 20
        (124.1076, 0.15, None),
        (27.3433, 3.1138, (1.48749, 70.24)),
        (69.6005, 0.5501, None),
        (374.5844, 0.62, (1.816, 46.62)),
        (13.6986, 6.0101, (1.48749, 70.24)),  # 25
        (-182.8772, 3.3952, None),
        (216.48, 4.6318, (1.64769, 33.79)),
        (-17.7709, 0.6499, (1.618, 63.33)),
        (37.3994, 1.3784, None),
        (-114.4399, 0.6099, (1.91082, 35.25)),  # 30
        (101.9416, 4.5805, None),
        (40.1053, 6.4182, (1.51633, 64.06)),
        (-34.7211, 13.6568, None),
        (-22.7269, 1.0, (1.48749, 70.24)),
        (-46.5944, 57.2033, None),  # 35
        (0.0, 3.2, (1.5168, 64.2)),
        (0.0, 1.0205, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
