"""US8687283B2/example-3: zoom lens, 11 elements, 5.28 to 68.7 mm, f/3.07 to 5.52. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d25
    1: (5.28, 3.07, 33.14, 0.61, 18.81, 8.78, 5.1),
    2: (24.95, 4.42, 7.87, 10.75, 3.8, 17.15, 11.63),
    3: (68.7, 5.52, 2.88, 15.69, 0.3, 29.99, 2.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.453349, -2.99311e-05, -5.26233e-05, 4.33313e-06, -1.75089e-07),
    16: (-0.333003, -7.12947e-05, -2.40686e-06, 4.24212e-08, 0.0),
    17: (894.41, 4.1755e-05, 0.0, 0.0, 0.0),
    24: (0.0, 3.6613e-05, 2.9818e-07, -4.38126e-09, 0.0),
}  # fmt: skip


def rows(d5, d15, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.137, 1.1, (1.84666, 23.8)),  # 1
        (19.417, 4.63, (1.497, 81.5)),
        (247.632, 0.1, None),
        (23.012, 3.07, (1.7725, 49.6)),
        (127.368, d5, None),  # 5
        (535.197, 1.05, (1.85135, 40.1)),
        (5.725, 2.95, None),
        (-12.888, 0.6, (1.883, 40.8)),
        (23.264, 0.1, None),
        (12.789, 1.74, (1.94595, 18)),  # 10
        (-184.479, 0.8, None),
        (0.0, 8.0, (1.834, 37.2)),
        (0.0, 0.0, None),
        (0.0, 0.0, None),
        (0.0, d15, None),  # 15
        (7.338, 2.62, (1.51633, 64.1)),
        (-286.656, 1.0, None),
        (0.0, 1.0, None),  # 18: stop
        (12.657, 0.6, (1.85026, 32.3)),
        (6.713, 1.45, None),  # 20
        (13.577, 3.57, (1.51633, 64.1)),
        (-8.617, 0.6, (1.834, 37.2)),
        (-17.316, d23, None),
        (65.386, 2.14, (1.48749, 70.2)),
        (-27.466, d25, None),  # 25
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 2.17, None),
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
