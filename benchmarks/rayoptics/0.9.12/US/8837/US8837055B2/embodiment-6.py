"""US8837055B2/embodiment-6: zoom lens, 16 elements, 46.35 to 169.75 mm, f/4.12 to 5.77. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d8, d10, d19, d26, d28
    1: (46.3504, 4.12045, 13.3944, 1.0, 5.3255, 29.2862, 8.2271, 8.3374, 16.957905),
    2: (88.6905, 5.25336, 6.8398, 16.9489, 5.0984, 13.5643, 9.5065, 7.058, 16.957044),
    3: (169.75, 5.76849, 3.634, 31.2394, 3.3722, 1.0, 3.1, 13.4646, 16.954983),
}

ASPHERES = {  # surface: K, A4, A6
    11: (0.0, -1.02115e-05, -1.05302e-08),
    12: (0.0, 3.20166e-06, 1.24871e-08),
    17: (0.0, -2.23016e-05, 2.24085e-09),
}  # fmt: skip


def rows(d5, d8, d10, d19, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.9538, 1.0, (1.80518, 25.5)),  # 1
        (42.5747, 4.9931, (1.497, 81.6)),
        (-396.4551, 0.15, None),
        (57.1057, 3.3683, (1.48749, 70.4)),
        (-1612.5577, d5, None),  # 5
        (674.999, 0.9, (1.8061, 33.3)),
        (15.5678, 2.1945, (1.94595, 18)),
        (29.6247, d8, None),
        (-33.3082, 0.7, (1.62041, 60.3)),
        (257.3856, d10, None),  # 10
        (18.9262, 4.0769, (1.7143, 38.9)),
        (-303.0649, 1.5, None),
        (0.0, 1.5701, None),  # 13: stop
        (101.7772, 0.8, (1.90366, 31.3)),
        (13.425, 3.857, (1.497, 81.6)),  # 15
        (200.2069, 6.4327, None),
        (23.0012, 3.8789, (1.5067, 70.5)),
        (-25.704, 0.8, (1.80518, 25.5)),
        (-33.8308, d19, None),
        (21.2256, 0.6, (1.83481, 42.7)),  # 20
        (12.9142, 3.8795, None),
        (-38.3393, 0.6, (1.7725, 49.6)),
        (18.917, 3.0076, (1.76182, 26.6)),
        (-51.1154, 0.15, None),
        (48.9473, 0.8154, (1.7725, 49.6)),  # 25
        (18.6416, d26, None),
        (17.4728, 3.1594, (1.5168, 64.2)),
        (29.439, d28, None),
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
