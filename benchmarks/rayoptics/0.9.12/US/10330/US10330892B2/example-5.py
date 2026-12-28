"""US10330892B2/example-5: miniature camera lens, 8 elements, 9.76 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 9.76 / 1.4
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.085, 1.383, (1.5443, 55.86)),  # 1
    (-22.067, 0.046, None),
    (52.315, 0.976, (1.5348, 55.66)),
    (-45.642, 0.083, None),
    (0.0, 0.168, None),  # 5: stop
    (4.997, 0.702, (1.6503, 21.54)),
    (3.241, 1.115, None),
    (33.871, 1.819, (1.5348, 55.66)),
    (-11.326, 0.197, None),
    (20.175, 0.847, (1.5348, 55.66)),  # 10
    (11.042, 0.966, None),
    (-32.105, 1.387, (1.5443, 55.86)),
    (-4.516, 0.03, None),
    (28.241, 1.677, (1.6142, 25.58)),
    (9.216, 1.05, None),  # 15
    (16.578, 0.976, (1.5348, 55.66)),
    (4.241, 0.55, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.619, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.135e-04, -5.549e-05, 4.888e-06, -1.265e-07, 0.0, 0.0, 0.0),
    2: (0.0, 5.471e-04, 6.748e-05, -3.587e-06, 2.83e-08, 0.0, 0.0, 0.0),
    3: (0.0, 1.066e-03, 3.489e-05, 3.711e-06, -3.416e-07, 0.0, 0.0, 0.0),
    4: (0.0, -1.202e-04, 1.116e-04, -5.746e-06, -2.968e-08, 0.0, 0.0, 0.0),
    6: (-0.1696, -1.085e-02, 1.028e-03, -8.211e-05, 3.033e-06, -4.838e-08, 0.0, 0.0),
    7: (-0.2347, -1.476e-02, 1.177e-03, -1.192e-04, 5.844e-06, -1.957e-07, 0.0, 0.0),
    8: (0.0, 2.274e-04, -2.336e-04, 2.42e-05, -2.312e-06, 0.0, 0.0, 0.0),
    9: (0.0, -2.481e-03, -9.496e-05, 1.87e-06, -3.985e-07, 0.0, 0.0, 0.0),
    10: (0.0, -6.384e-03, -1.112e-04, 6.306e-06, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -4.574e-03, -3.509e-05, -4.989e-06, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -8.538e-04, 2.978e-04, -3.947e-05, 1.143e-06, 0.0, 0.0, 0.0),
    13: (-1.537, -3.218e-04, 1.867e-04, -2.354e-05, 9.332e-07, 0.0, 0.0, 0.0),
    14: (0.0, -2.096e-03, 4.652e-05, -4.117e-05, 4.988e-06, -2.694e-07, 5.378e-09, 0.0),
    15: (0.0, -1.428e-03, -3.814e-04, 3.678e-05, -1.893e-06, 5.84e-08, -9.962e-10, 7.125e-12),
    16: (0.0, -1.018e-02, 2.357e-04, 1.539e-05, -8.96e-07, 1.713e-08, -1.163e-10, 0.0),
    17: (-5.064, -6.167e-03, 2.863e-04, -1.01e-05, 2.53e-07, -3.572e-09, 2.053e-11, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
