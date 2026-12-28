"""US12386162B2/example-26: camera lens, 13 elements, 51.6 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 51.6 / 1.44
HALF_FIELD = 22.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-171.72474, 2.0, (1.62588, 35.7)),  # 1
    (35.44631, 5.392, (1.94594, 18)),
    (74.33039, 6.97, None),
    (-53.50931, 3.61, (1.7552, 27.6)),
    (91.70821, 0.2, None),  # 5
    (74.06522, 7.512, (1.90265, 35.7)),
    (-104.97613, 0.1, None),
    (56.97323, 7.742, (1.85135, 40.1)),
    (-173.82221, 0.2, None),
    (38.89486, 12.894, (1.59319, 67.9)),  # 10
    (-34.37837, 1.5, (1.74077, 27.7)),
    (37.65571, 4.597, None),
    (0.0, 13.416, None),  # 13: stop
    (-22.59808, 1.1, (1.64769, 33.7)),
    (-145.29857, 1.447, None),  # 15
    (85.83165, 6.797, (1.77377, 47.2)),
    (-32.92442, 1.0, None),
    (-62.36306, 6.4, (1.49782, 82.6)),
    (-26.53221, 2.5, None),
    (-15532.876, 5.451, (1.94594, 18)),  # 20
    (-42.26207, 4.169, (1.7552, 27.6)),
    (1509.2176, 3.688, None),
    (-47.39475, 1.9, (1.88202, 37.2)),
    (0.0, 10.5, None),
    (0.0, 1.6, (1.5168, 64.1)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.10048e-06, 1.15261e-10, 4.34134e-12, -9.02791e-16),
    9: (0.0, 2.5348e-06, -1.36378e-09, 6.90741e-12, -6.44423e-15),
    16: (0.0, -2.74525e-06, 1.7116e-08, -1.40699e-11, 1.45752e-14),
    17: (0.0, 1.20601e-05, 1.19411e-08, 3.7442e-11, -3.48136e-14),
    23: (0.0, 1.37602e-06, -3.97295e-09, 7.39073e-12, -9.76367e-15),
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
# From surface 24.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
