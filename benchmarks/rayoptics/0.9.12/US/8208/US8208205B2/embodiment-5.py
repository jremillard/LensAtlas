"""US8208205B2/embodiment-5: zoom lens, 6 elements, 6.45 to 18.38 mm, f/3.47 to 5.76. RayOptics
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
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13
    1: (6.45, 3.47, 31.03, 12.65, 8.47, 0.770499),
    2: (12.42, 4.61, 17.35, 3.48, 12.75, 0.784112),
    3: (18.38, 5.76, 11.92, 0.26, 17.04, 0.793842),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.299139, -2.09906e-04, -1.14452e-06, -4.24186e-08, -1.01305e-09),
    6: (-0.0354293, 2.52651e-04, 3.28482e-05, 3.35529e-06, -1.99174e-09),
    7: (0.0, 2.05945e-03, 0.0, 0.0, 0.0),
    9: (-0.663664, 1.38879e-03, 1.27948e-04, 1.06421e-05, 1.79907e-06),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-37.703, 0.6, (1.919, 35.8)),  # 1
        (7.285, 0.17, (1.52421, 51.4)),
        (7.285, 1.35, None),
        (11.616, 1.3, (2.0196, 21.5)),
        (40.523, d5, None),  # 5
        (4.821, 1.9, (1.80139, 45.5)),  # 6: stop
        (-19.121, 0.11, None),
        (-177.727, 0.9, (1.84666, 23.8)),
        (5.422, 0.77, None),
        (-7.222, 0.7, (1.59201, 67)),  # 10
        (-5.131, d11, None),
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, d13, None),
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
