"""US8587880B2/example-2: camera lens, 8 elements, 23.7 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 23.7 / 2.06
HALF_FIELD = 30.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.343, 0.91, (1.72825, 28.5)),  # 1
    (9.197, 3.26, (1.883, 40.8)),
    (69.15, 0.9, None),
    (0.0, 4.53, None),  # 4: stop
    (-17.718, 2.17, (1.883, 40.8)),  # 5
    (-13.534, 0.53, None),
    (-10.422, 0.91, (1.5927, 35.3)),
    (12.968, 7.26, (1.883, 40.8)),
    (-17.423, 0.2, None),
    (209.56, 2.5, (1.69098, 52.9)),  # 10
    (222.28, 4.6, None),
    (-12.378, 1.1, (1.80809, 22.8)),
    (-41.486, 0.2, None),
    (46.912, 3.06, (1.883, 40.8)),
    (0.0, 2.8, None),  # 15
    (0.0, 2.33, (1.5168, 64.2)),
    (0.0, 1.075992, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, 1.5387555e-03, -1.0083693e-03, 2.5302484e-04, -3.7318858e-05, 1.2445779e-06, 1.7628586e-07, -2.256765e-09, -1.3165662e-09, -7.4020544e-11, 2.2800065e-12, 6.8038651e-13, 5.4081154e-14, -2.6496639e-16, -3.0600663e-16, 3.3201824e-17, 5.6387536e-18, -1.7292708e-19, -1.0548607e-19),
    11: (-1.0, 2.0469475e-03, -1.1954551e-03, 2.8785088e-04, -3.6269736e-05, 1.0269057e-06, 7.6926863e-08, 4.4207274e-09, 2.5592898e-11, -4.7317498e-11, -6.663465e-12, -3.9103897e-13, 1.0351808e-14, 5.0304164e-15, 3.282499e-16, 6.0133134e-17, 2.1900407e-18, -2.6472656e-19, -6.9192484e-20),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 15, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
