"""US9588320B1/embodiment-4: wide-angle lens, 6 elements, 3.458 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.458 / 1.6
HALF_FIELD = 70.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.82143808, 0.854, (1.497, 81.61)),  # 1
    (4.526040094, 1.933, None),
    (6.048242554, 0.696, (1.565, 58)),
    (2.604224743, 3.998, None),
    (24.02357352, 3.274, (2.003, 19.32)),  # 5
    (15.89590754, 0.684, None),
    (0.0, -0.454, None),  # 7: stop
    (9.770584895, 1.611, (1.565, 58)),
    (-6.260698691, 0.833, None),
    (7.867856365, 5.055, (1.565, 58)),  # 10
    (-4.826558934, 0.076, None),
    (-4.233384205, 0.965, (1.65, 21.4)),
    (-10.84267962, 0.5, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 4.126, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.895753, -6.872493e-04, -5.713381e-05, -4.922138e-07, 4.37928e-08),
    4: (-0.5305419, -5.196963e-04, -9.126514e-05, 7.401893e-06, -1.324272e-06),
    8: (1.287252, 4.118629e-04, -1.136292e-05, -2.276806e-06, 9.598033e-08),
    9: (-0.07238133, 8.346616e-05, 3.769059e-06, -9.982125e-07, 7.40288e-08),
    10: (-1.102549, -3.694356e-04, -6.297694e-05, 2.259523e-06, -4.631574e-07),
    11: (-0.03507269, -3.892551e-04, 4.799095e-05, 8.167494e-06, -3.644669e-07),
    12: (0.08157804, 2.276216e-03, 1.211605e-04, -4.236754e-07, 3.715526e-07),
    13: (-16.79229, 1.527674e-03, 6.710888e-05, -4.237391e-06, 4.259586e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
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
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
