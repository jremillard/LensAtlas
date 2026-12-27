"""US11231566B2/example-3: zoom lens, 13 elements, 24.72 to 67.9 mm, f/4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d19, d23
    1: (24.72, 4.0, 43.5, 2.0, 25.688, 3.296, 13.398),
    2: (46.31, 4.0, None, 21.368, 8.326, 3.36, 23.808),
    3: (67.9, 4.0, None, 35.662, 2.837, 1.742, 34.489),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 8.89487e-06, -5.32351e-08, 1.1534e-10, -9.61968e-14),
    5: (-1.0, 3.06664e-05, 4.1974e-08, -3.7817e-10, 1.10549e-12),
    11: (0.0, -1.43493e-05, -1.64931e-08, -1.16757e-10, 5.0694e-13),
    18: (0.0, -5.15936e-06, -8.80397e-08, 2.0454e-09, -5.99297e-12),
    19: (0.0, 3.60122e-05, -1.84722e-07, 2.16592e-09, -2.51269e-12),
    22: (0.0, 3.47799e-05, -5.63856e-07, 5.11223e-09, -2.14413e-11),
    23: (0.0, 4.08762e-05, -4.22039e-07, 3.84567e-09, -1.33757e-11),
}  # fmt: skip


def rows(d3, d9, d19, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.76586, 2.265, (1.91255, 19.4)),  # 1
        (66.23033, 7.686, (1.72916, 54.6)),
        (2195.991, d3, None),
        (277.38836, 2.0, (1.88079, 37.3)),
        (17.49175, 8.77, None),  # 5
        (-57.48461, 1.5, (1.49782, 82.6)),
        (51.02263, 0.15, None),
        (35.0647, 4.055, (2.0437, 27.2)),
        (245.04447, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (26.08134, 2.954, (1.4971, 81.5)),
        (64.38198, 0.15, None),
        (42.81458, 3.0, (1.85896, 22.7)),
        (-408.89472, 1.73, None),
        (33.86607, 4.307, (1.49782, 82.6)),  # 15
        (-67.66664, 1.5, (1.85896, 22.7)),
        (20.59315, 3.307, None),
        (24.88849, 5.009, (1.4971, 81.5)),
        (-20.31236, d19, None),
        (-55.34887, 2.804, (1.92119, 24)),  # 20
        (-30.11397, 1.627, None),
        (-37.35916, 1.5, (1.79864, 45.4)),
        (56.50097, d23, None),
        (-115.79135, 1.614, (1.48749, 70.3)),
        (-121.94772, 13.0, None),  # 25
        (0.0, 1.5, (1.5168, 64.1)),
        (0.0, 0.101, None),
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
    # From surface 25, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
