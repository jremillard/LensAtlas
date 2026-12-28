"""US9250423B2/embodiment-1: zoom lens, 12 elements, 45.4 to 144.001 mm, f/4.16 to 5.72. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18, d20
    1: (45.4003, 4.16055, 13.4581, 6.2201, 17.425, 1.5276, 17.847, 0.45),
    2: (80.8558, 5.26971, 7.5469, 20.5205, 7.4271, 4.2263, 17.6411, 7.955),
    3: (144.0007, 5.72474, 4.2736, 43.6127, 0.7122, 1.7229, 22.1275, 12.6869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.26572e-05, 6.4475e-10, -3.30806e-10, 2.05826e-12),
    16: (0.0, 1.34361e-05, -2.3166e-07, 8.10613e-09, -9.04381e-11),
}  # fmt: skip


def rows(d3, d8, d16, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.919, 1.1, (1.8061, 33.3)),  # 1
        (33.6128, 4.2328, (1.5168, 64.2)),
        (-270.564, d3, None),
        (-154.1576, 0.7, (1.8061, 33.3)),
        (16.1505, 2.2324, (1.94595, 18)),  # 5
        (51.4756, 1.1405, None),
        (-56.4347, 0.7, (1.72825, 28.3)),
        (75.9887, d8, None),
        (20.7439, 3.033, (1.80998, 40.9)),
        (-112.6495, 0.2922, None),  # 10
        (13.9339, 3.5211, (1.72916, 54.7)),
        (-141.736, 1.4681, (2.001, 29.1)),
        (11.2002, 3.6644, None),
        (0.0, 2.6027, None),  # 14: stop
        (22.1882, 1.9246, (1.5176, 63.5)),  # 15
        (-80.7684, d16, None),
        (40.2524, 0.6, (1.7725, 49.6)),
        (17.314, d18, None),
        (-23.0443, 0.7, (1.48749, 70.4)),
        (-50.2035, d20, None),  # 20
        (-64.6127, 2.1372, (1.84666, 23.8)),
        (-27.9667, 18.3811, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
