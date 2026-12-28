"""US9250425B2/embodiment-1: zoom lens, 11 elements, 18.55 to 53.405 mm, f/3.59 to 5.74. RayOptics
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
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d17
    1: (18.55, 3.59, 39.13, 34.227, 4.903, 2.492, 1.903),
    2: (31.477, 4.62, 24.79, 17.643, 2.328, 1.501, 22.052),
    3: (53.405, 5.74, 14.88, 1.2, 3.617, 4.095, 34.613),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.25e-05, -7.58e-08, 1.5e-10),
    4: (0.0, 1.32e-05, -8.8e-08, 2.65e-11),
    7: (0.0, -2.03e-05, -2e-08, 6.03e-10),
    8: (0.0, 1.51e-05, 8.77e-08, 8.92e-11),
    12: (0.0, -4.3e-05, 1.51e-08, -7.98e-10),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.336, 1.2, (1.72916, 54.67)),  # 1
        (17.377, 7.021, None),
        (231.666, 1.2, (1.58313, 59)),
        (21.665, 4.096, None),
        (26.995, 3.811, (1.8061, 33.27)),  # 5
        (70.117, d6, None),
        (16.358, 3.432, (1.68997, 53)),
        (-72.661, 0.872, None),
        (95.614, 0.8, (1.6727, 32.17)),
        (18.418, 2.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (43.117, 1.0, (1.68475, 31.22)),
        (17.933, 4.27, (1.497, 81.61)),
        (-17.933, d14, None),
        (-147.518, 1.541, (1.84666, 23.78)),  # 15
        (-23.382, 1.0, (1.80611, 40.73)),
        (27.038, d17, None),
        (132.937, 2.731, (1.72916, 54.67)),
        (-53.118, 1.0, (1.69895, 30.05)),
        (-348.465, 18.0, None),  # 20
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 3.2, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
