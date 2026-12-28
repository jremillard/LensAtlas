"""US20210294073A1/example-1: camera lens, 12 elements, 78.68 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 78.68 / 1.75
HALF_FIELD = 19

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    14: (0.0, 0.0, -1.0088242e-06, -2.6513493e-07, 1.7071672e-08, 8.2564362e-10, -1.0054449e-12, -1.7643417e-11, 6.0868319e-13, 4.7629976e-14, 1.3561314e-17, -1.9007385e-16, 5.4134773e-18, -6.3292092e-19, 6.8084206e-21, 4.8308631e-21, -1.8685654e-22, -3.6580337e-24, 1.880646e-25),
    15: (0.0, 0.0, 1.3965451e-07, -2.3150181e-07, 1.5432308e-08, 4.7477332e-10, -8.1934546e-11, -8.2435003e-13, 1.574072e-13, 1.2547704e-14, -9.8161787e-16, -1.6440179e-17, 3.9921882e-18, -7.9972791e-20, -7.0611745e-21, 1.5944044e-22, 3.8876927e-24, 5.0171611e-25, -2.1180317e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.3255, 4.66, (1.79952, 42.25)),  # 1
    (206.9226, 2.75, None),
    (-420.0742, 1.68, (1.72825, 28.31)),
    (227.5627, 16.34, None),
    (41.3284, 7.02, (1.755, 52.34)),  # 5
    (285.6388, 0.2, None),
    (28.5038, 8.21, (1.43875, 94.66)),
    (329.044, 1.63, (1.57099, 50.8)),
    (17.9857, 9.8099, None),
    (0.0, 6.0118, None),  # 10: stop
    (-40.9786, 5.42, (1.43875, 94.66)),
    (-17.3114, 1.2, (1.6727, 32.18)),
    (-62.541, 6.01, None),
    (-146.6394, 7.26, (1.81, 41)),
    (-33.0799, 2.32, None),  # 15
    (145.617, 8.67, (1.883, 39.22)),
    (-48.319, 1.94, (1.5927, 35.31)),
    (0.0, 2.33, None),
    (-105.4941, 1.3, (1.5168, 64.21)),
    (0.0, 2.89, None),  # 20
    (-86.5553, 1.3, (1.64769, 33.84)),
    (0.0, 20.1247, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.05, None),
]


def build(angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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


lens = build(HALF_FIELD)
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
