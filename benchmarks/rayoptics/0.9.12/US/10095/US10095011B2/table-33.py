"""US10095011B2/table-33: zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d32
    1: (16.48, 2.9, 42.0, 2.794, 20.451, 7.37, 37.498987),
    2: (28.36, 2.9, 26.8, 15.364, 8.497, 3.126, 51.002554),
    3: (48.5, 2.9, 16.3, 28.111, 1.1, 1.0, 68.1097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.081e-05, -4.656e-08, 2.295e-10, -6.611e-13, 1.09e-15),
    18: (0.0, -1.87e-06, -2.03e-09, -6.319e-12, 3.177e-14, 0.0),
    27: (0.0, 2.638e-05, 7.548e-09, 2.182e-11, -1.747e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (455.149, 1.5, (1.84666, 23.8)),  # 1
        (131.963, 4.942, (1.7725, 49.6)),
        (546.122, 0.15, None),
        (52.585, 5.486, (1.755, 52.3)),
        (136.227, d5, None),  # 5
        (81.763, 0.3, (1.52972, 42.7)),
        (53.214, 1.2, (1.883, 40.8)),
        (14.964, 9.652, None),
        (-37.59, 1.0, (1.883, 40.8)),
        (57.045, 0.426, None),  # 10
        (40.427, 5.097, (1.65412, 39.7)),
        (-29.345, 1.727, None),
        (-18.881, 1.0, (1.72916, 54.7)),
        (101.578, 3.36, (1.84666, 23.8)),
        (-45.58, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (50.631, 4.684, (1.7725, 49.5)),
        (-76.96, 0.2, None),
        (35.316, 4.546, (1.43875, 95)),
        (-152.635, 3.818, None),  # 20
        (-34.238, 1.2, (1.83481, 42.7)),
        (81.143, d22, None),
        (35.069, 6.684, (1.497, 81.6)),
        (-41.334, 1.0, None),
        (527.008, 2.2, (1.84666, 23.8)),  # 25
        (74.427, 0.5, (1.52972, 42.7)),
        (565.323, 2.115, None),
        (-65.06, 1.0, (1.90366, 31.3)),
        (75.191, 5.88, (1.497, 81.6)),
        (-35.471, 1.0, None),  # 30
        (-273.505, 5.371, (1.72, 43.7)),
        (-40.134, d32, None),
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
