"""US11150451B2/example-7: zoom lens, 13 elements, 51.5 to 242.46 mm, f/4.45 to 6.35. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d18, d22, d24
    1: (51.5, 4.45, 16.3, 7.439, 52.75, 8.81, 5.129, 15.999707),
    2: (146.99, 5.16, None, 53.047, 17.177, 7.217, 16.686, 15.98971),
    3: (242.46, 6.35, None, 60.838, 2.577, 3.78, 36.933, 15.959494),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -5.26085e-06, -1.54081e-09, -2.6426e-11),
}  # fmt: skip


def rows(d5, d10, d18, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (116.77666, 2.0, (1.8919, 37.1)),  # 1
        (66.26478, 8.804, (1.49782, 82.6)),
        (-157.07732, 0.15, None),
        (56.71957, 3.051, (1.48749, 70.3)),
        (72.61791, d5, None),  # 5
        (-136.32692, 1.5, (1.618, 63.3)),
        (90.78344, 1.745, None),
        (-67.4603, 1.5, (1.618, 63.3)),
        (43.53314, 2.942, (1.84666, 23.8)),
        (121.70198, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (21.27766, 6.876, (1.55332, 71.7)),
        (-187.46379, 9.566, None),
        (22.50666, 4.454, (1.49782, 82.6)),
        (-22.13521, 1.5, (1.95375, 32.3)),  # 15
        (21.56753, 6.178, None),
        (40.28651, 5.404, (1.69895, 30.1)),
        (-39.80095, d18, None),
        (-31.69688, 2.781, (1.62004, 36.4)),
        (-20.94278, 5.719, None),  # 20
        (-17.59612, 1.5, (1.618, 63.3)),
        (128.08217, d22, None),
        (-151.04365, 2.691, (1.48749, 70.3)),
        (-69.67045, d24, None),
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
