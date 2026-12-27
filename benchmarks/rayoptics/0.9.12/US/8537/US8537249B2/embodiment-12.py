"""US8537249B2/embodiment-12: camera lens, 14 elements, 41.2 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 41.2 / 4.12
HALF_FIELD = 15.1834

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.1363, 4.5747, (1.48749, 70.4)),  # 1
    (-287.823, 0.15, None),
    (42.4643, 1.0, (1.85026, 32.3)),
    (29.1741, 5.0, (1.497, 81.6)),
    (89.6129, 1.2958, None),  # 5
    (-1358.6494, 0.8, (1.8061, 33.3)),
    (12.9241, 2.2827, (1.94595, 18)),
    (26.685, 1.4468, None),
    (-33.8094, 0.7, (1.8042, 46.5)),
    (144.8514, 19.3261, None),  # 10
    (17.6399, 3.9021, (1.73077, 40.5)),
    (1055.632, 1.5001, None),
    (0.0, 1.5001, None),  # 13: stop
    (32.0323, 0.8, (1.90366, 31.3)),
    (11.6011, 3.1608, (1.48749, 70.4)),  # 15
    (27.4878, 1.6, None),
    (19.6508, 4.9794, (1.58913, 61.3)),
    (-18.4676, 0.7, (1.76182, 26.6)),
    (-29.1313, 2.6, None),
    (41.2887, 0.7, (1.7725, 49.6)),  # 20
    (17.0814, 22.0703, None),
    (-23.6745, 0.8, (1.8042, 46.5)),
    (220.8226, 1.5, None),
    (46.8017, 3.5601, (1.84666, 23.8)),
    (-70.7377, 15.049438, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.47062e-05, -1.8289e-07, -7.93195e-10, -4.5744e-11),
    12: (0.0, -8.641e-06, -5.26895e-08, -5.1272e-09, -8.0474e-12),
    17: (0.0, -3.42952e-05, 1.68516e-07, -5.58098e-09, 5.7277e-11),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
