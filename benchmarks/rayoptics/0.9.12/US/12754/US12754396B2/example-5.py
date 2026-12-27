"""US12754396B2/example-5: wide-angle lens, 15 elements, 24.579 mm, f/2.57. RayOptics 0.9.12.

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
EPD = 24.579 / 2.57
HALF_FIELD = 49.0777

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.2993, 1.5, (1.70154, 41.1)),  # 1
    (18.6934, 5.2143, None),
    (28.0612, 1.5, (1.4971, 81.6)),
    (17.5589, 9.7611, None),
    (-173.5656, 2.9204, (1.497, 81.6)),  # 5
    (27.7368, 0.01, (1.56732, 42.8)),
    (27.7368, 10.0, (1.85883, 30)),
    (2347.7072, 7.4861, None),
    (-44.0555, 1.1, (1.92119, 24)),
    (46.966, 0.3, None),  # 10
    (30.365, 10.0, (1.81055, 41.1)),
    (-66.5231, 1.606, None),
    (0.0, 0.3, None),  # 13: stop
    (39.3978, 1.2, (1.8042, 46.5)),
    (20.8583, 0.01, (1.56732, 42.8)),  # 15
    (20.8583, 7.6514, (1.55032, 75.5)),
    (-23.6634, 0.869, None),
    (77.3835, 4.4953, (1.98612, 16.5)),
    (-281.7027, 0.8279, None),
    (-149.208, 1.5914, (1.68948, 31)),  # 20
    (27.1805, 8.9473, None),
    (75.4137, 7.4976, (1.497, 81.6)),
    (-30.1271, 3.5237, None),
    (-101.2535, 3.0, (1.85451, 25.2)),
    (47.5704, 1.6736, None),  # 25
    (79.3834, 7.8791, (1.4971, 81.6)),
    (-154.5118, 15.8, None),
    (0.0, 1.8, (1.5168, 64.2)),
    (0.0, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.63543e-05, -2.76476e-07, 8.71329e-10, -1.26754e-12, 0.0),
    4: (0.0, 3.76682e-05, -2.99795e-07, 2.37778e-10, 2.19791e-12, -1.01361e-14),
    11: (0.0, -2.07198e-06, 2.14441e-08, 1.82032e-10, -2.61081e-12, 7.15593e-15),
    12: (0.0, 2.32573e-05, 2.05519e-08, 6.45729e-10, -4.68102e-12, 1.08705e-14),
    20: (0.0, -7.12206e-06, 8.13995e-08, -4.60553e-10, 9.00798e-13, 0.0),
    21: (0.0, -4.97272e-06, 7.86253e-08, -4.40131e-10, 6.96357e-13, 0.0),
    26: (0.0, -4.16079e-06, -3.92057e-08, 1.11311e-10, -1.89097e-13, 0.0),
    27: (0.0, 1.40928e-05, -3.61994e-08, 6.91797e-11, -7.15666e-14, 0.0),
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
# From surface 27, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
