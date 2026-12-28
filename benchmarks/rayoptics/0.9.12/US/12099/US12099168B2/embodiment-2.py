"""US12099168B2/embodiment-2: telephoto lens, 7 elements, 35.947 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 35.947 / 2.4
HALF_FIELD = 6.2233

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.6159079, 7.752, (1.544, 55.96)),  # 1
    (-59.0140599, 0.626, None),
    (-132.236055, 1.5, (1.635, 23.96)),
    (23.01782325, 2.061, None),
    (0.0, -0.849, None),  # 5: stop
    (13.43477595, 2.345, (1.544, 55.96)),
    (15.89464857, 6.879, None),
    (101.6641378, 2.856, (1.544, 55.96)),
    (34.96056908, 2.355, None),
    (124.2144236, 0.979, (1.635, 23.96)),  # 10
    (-159.1760879, 6.483, None),
    (30.06457162, 2.727, (1.635, 23.96)),
    (-41.1530181, 1.112, None),
    (-12.08912518, 1.022, (1.661, 20.36)),
    (-466.5593131, 0.051, None),  # 15
    (0.0, 0.3, (1.517, 64.17)),
    (0.0, 1.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.08895134, -1.809506e-05, -8.798145e-07, 2.689089e-08, -2.372734e-10, -1.107104e-11, 2.228603e-13, -1.007034e-15, 0.0),
    2: (30.81834, -1.217802e-04, -3.449278e-05, 4.009154e-06, -1.913027e-07, 4.661685e-09, -5.771966e-11, 2.929955e-13, 0.0),
    3: (245.6512, -9.47549e-05, -4.70229e-05, 5.267259e-06, -2.433232e-07, 5.71738e-09, -6.848178e-11, 3.430828e-13, 0.0),
    4: (-1.713797, -2.466739e-04, 1.053124e-05, -1.811537e-06, 1.617333e-07, -6.383177e-09, 1.116321e-10, -6.948886e-13, 0.0),
    6: (-7.601429, -2.720897e-04, 5.226481e-05, -5.059812e-06, 2.538018e-07, -6.55149e-09, 6.864396e-11, 0.0, 0.0),
    7: (-1.008691, -3.375681e-04, 4.70909e-05, -2.303591e-06, -3.709292e-08, 7.387205e-09, -2.651393e-10, 3.433839e-12, 0.0),
    8: (439.0903, -3.751101e-05, 8.92282e-05, -7.944176e-06, 8.560349e-08, 1.777977e-08, -9.114866e-10, 1.359254e-11, 0.0),
    9: (48.46186, -5.442229e-04, 1.854854e-04, -1.682398e-05, -6.617144e-08, 8.615509e-08, -4.71993e-09, 8.035198e-11, 0.0),
    10: (739.9984, -1.164182e-03, 3.323586e-04, -5.055568e-05, 3.782321e-06, -1.681216e-07, 8.367862e-09, -4.122174e-10, 8.390643e-12),
    11: (748.6971, -3.962517e-04, 2.521682e-04, -4.416845e-05, 3.925381e-06, -2.283469e-07, 1.278818e-08, -5.603858e-10, 1.047003e-11),
    12: (38.06695, 1.312916e-03, 6.205182e-05, -1.926977e-05, 1.933355e-06, -1.103121e-07, 3.587298e-09, -5.4746e-11, 0.0),
    13: (-57.85595, 1.48955e-03, 2.124973e-05, -1.105154e-05, -6.045773e-07, 1.208799e-07, -5.89142e-09, 9.891621e-11, 0.0),
    14: (4.668471, 3.00565e-03, -1.110533e-03, 2.116296e-04, -2.57572e-05, 1.735457e-06, -5.863833e-08, 7.827346e-10, 0.0),
    15: (-2500.0, 3.874167e-03, -1.283504e-03, 2.269596e-04, -2.419111e-05, 1.509518e-06, -5.025789e-08, 6.996508e-10, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
