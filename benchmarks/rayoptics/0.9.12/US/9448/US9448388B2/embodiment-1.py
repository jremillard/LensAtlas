"""US9448388B2/embodiment-1: miniature camera lens, 5 elements, 3.732 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 3.732 / 2.05
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.30784, None),  # 1: stop
    (1.48285, 0.587988, (1.5441, 56.1)),
    (4.54742, 0.511659, None),
    (-9.33807, 0.306624, (1.6425, 22.465)),
    (-12.8028, 0.366935, None),  # 5
    (-1.02094, 0.308255, (1.6425, 22.465)),
    (-1.2492, 0.05, None),
    (2.18916, 0.512923, (1.5441, 56.1)),
    (-31.3936, 0.44596, None),
    (-2.86353, 0.328302, (1.514, 57.1538)),  # 10
    (5.75188, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.58424, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-1.83479, 6.89867e-02, 2.3574e-02, -4.26369e-02, 5.63746e-03, 7.4674e-02, -6.93116e-02, -2.04867e-02, 1.9991e-02),
    3: (-20.595808, 2.25678e-02, -6.1785e-02, 5.82944e-02, -2.73938e-02, -2.45759e-01, 3.43401e-01, -1.28084e-01, -2.32031e-02),
    4: (16.674705, -1.11828e-01, -6.6288e-02, -3.3519e-02, -7.28886e-02, 4.05955e-02, 1.60451e-01, 1.24448e-01, -1.94856e-01),
    5: (11.425456, -4.19899e-02, -1.88072e-02, -6.98321e-02, -1.13079e-02, 6.79127e-02, 2.83769e-02, -2.45035e-02, 2.90241e-02),
    6: (-4.642191, -7.09315e-02, 9.6584e-02, -7.32044e-03, -8.9674e-02, -3.70146e-02, 5.00641e-02, 7.50413e-02, -5.10392e-02),
    7: (-1.197201, 3.64395e-02, 2.22356e-02, 7.09828e-03, 5.0574e-03, -4.51124e-04, -1.84003e-03, -1.28118e-03, 4.09004e-04),
    8: (-20.458388, -1.75641e-02, -2.8724e-03, -2.5636e-04, 7.39189e-05, -5.53116e-08, 8.16043e-06, 2.10395e-06, -1.21664e-06),
    9: (-50.0, -7.82211e-04, -2.4711e-04, -3.7813e-04, -1.22232e-04, -1.50294e-05, -5.41743e-07, 2.9882e-07, 2.73321e-07),
    10: (-2.907359, -1.58711e-03, -3.46504e-03, 4.52459e-03, 1.05841e-04, -5.57252e-04, 4.41714e-05, 1.80752e-05, -2.27031e-06),
    11: (-50.0, -2.46339e-02, 6.61804e-04, 1.54143e-04, -2.83264e-05, -5.78839e-06, -2.91861e-07, 8.25778e-08, -9.87595e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
