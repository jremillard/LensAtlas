"""US9995925B2/embodiment-1: lens with several focus positions, 3 elements, 54 mm, f/15.43.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1

POSITIONS = {  # focal length, F-number, half field, d1
    1: (54.0, 15.43, 44.6, 10.0),
    2: (54.0, 15.43, 39.29, 20.0),
    3: (54.0, 15.43, 34.74, 26.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -5.38982e-06, 9.26789e-09, -1.39354e-11, 6.77348e-15, 0.0),
    6: (0.0, 3.46712e-08, 2.77586e-10, -2.61351e-12, 2.81884e-15, -8.40445e-19),
    7: (0.0, 1.88792e-08, -5.57207e-10, -2.29416e-13, -8.72376e-17, 0.0),
}  # fmt: skip


def rows(d1):
    """Surfaces 1 to 7: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, d1, None),  # 1: stop
        (227.321, 12.75, (1.6968, 55.5)),
        (-41.564, 0.15, None),
        (-89.228, 4.0, (1.84666, 23.8)),
        (443.027, 1.74, None),  # 5
        (-5614.701, 15.4, (1.7725, 49.6)),
        (-65.143, 46.75, None),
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
