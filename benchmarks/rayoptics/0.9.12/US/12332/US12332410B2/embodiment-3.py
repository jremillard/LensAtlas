"""US12332410B2/embodiment-3: miniature camera lens, 10 elements, 7.77 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.77 / 2
HALF_FIELD = 43.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.68, None),  # 1: stop
    (3.074, 0.9308, (1.541, 47.2)),
    (15.155, 0.03, None),
    (14.092, 0.2155, (1.686, 18.4)),
    (6.322, 0.36, None),  # 5
    (10.798, 0.4213, (1.686, 18.4)),
    (10.997, 0.2313, None),
    (-224.305, 0.5063, (1.544, 56)),
    (-10.638, 0.0708, None),
    (-10.423, 0.4256, (1.566, 37.4)),  # 10
    (-9.876, 0.77, None),
    (8.722, 0.4245, (1.66, 20.4)),
    (6.958, 0.4387, None),
    (-6.955, 0.5425, (1.544, 56)),
    (-5.578, 0.1724, None),  # 15
    (7.928, 0.5915, (1.587, 28.3)),
    (6.307, 0.0917, None),
    (6.098, 0.7433, (1.544, 56)),
    (8.151, 0.619, None),
    (-32.388, 1.1059, (1.534, 56)),  # 20
    (4.837, 0.079, None),
    (0.0, 0.521, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2187, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.6249593, 1.288589e-03, 3.491179e-03, -2.991572e-03, 1.582798e-03, -4.788577e-04, 7.722371e-05, -5.355678e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-54.7974, -3.557917e-03, 1.463462e-02, -1.357452e-02, 6.367566e-03, -1.671258e-03, 2.334137e-04, -1.372672e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-25.36946, -2.272792e-03, 1.74839e-02, -1.631512e-02, 8.037865e-03, -2.210325e-03, 3.265041e-04, -2.01744e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.499215, 2.032382e-04, 3.643167e-03, -2.79069e-03, 1.021682e-03, -1.049151e-04, -2.015653e-05, 4.725749e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (2.407796, -1.470671e-02, 1.461158e-03, -2.197716e-03, 1.274467e-03, -2.798877e-04, 2.550869e-05, 6.651027e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-8.18917, -9.919358e-03, 1.211825e-03, -1.886633e-03, 1.091209e-03, -1.655968e-04, -6.756522e-06, 3.568317e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-99.0, -7.401831e-03, 1.301288e-02, -1.539672e-02, 1.056831e-02, -4.616848e-03, 1.274732e-03, -2.058749e-04, 1.482265e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (5.842629, -8.061695e-03, 6.509769e-03, 7.02205e-03, -1.490489e-02, 1.059546e-02, -4.029238e-03, 8.825147e-04, -1.06164e-04, 5.466478e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-61.86962, -1.907141e-02, 2.222677e-02, -1.785805e-02, 7.702643e-03, -2.146533e-03, 4.638254e-04, -7.572072e-05, 7.29068e-06, -2.741444e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-49.14059, -8.89851e-03, -4.691129e-04, 3.564433e-03, -4.674705e-03, 2.779957e-03, -9.356114e-04, 1.848731e-04, -1.99545e-05, 9.103037e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (1.747726, -2.542826e-02, 1.716905e-02, -2.284987e-02, 1.982839e-02, -1.141403e-02, 4.382967e-03, -1.128875e-03, 1.921936e-04, -2.070501e-05, 1.276028e-06, -3.421722e-08, 0.0, 0.0, 0.0),
    13: (-0.5558994, -1.386895e-02, -2.840729e-03, 2.725814e-03, -1.315324e-03, 3.60351e-04, -5.967444e-05, 5.942945e-06, -3.328212e-07, 8.923263e-09, -7.142425e-11, 0.0, 0.0, 0.0, 0.0),
    14: (-0.4349758, 2.54997e-02, -1.908957e-02, 9.384883e-03, -3.57323e-03, 9.54848e-04, -1.671169e-04, 1.862575e-05, -1.273862e-06, 4.874127e-08, -7.984826e-10, 0.0, 0.0, 0.0, 0.0),
    15: (-0.362355, 3.39523e-03, -1.738994e-03, -6.137856e-04, 3.566168e-04, -7.323791e-05, 9.234034e-06, -7.999269e-07, 4.52324e-08, -1.437884e-09, 1.868196e-11, 0.0, 0.0, 0.0, 0.0),
    16: (-12.33726, -2.686956e-02, 1.344673e-02, -7.473697e-03, 2.814632e-03, -7.076445e-04, 1.17464e-04, -1.284542e-05, 9.14842e-07, -4.082424e-08, 1.036954e-09, -1.145315e-11, 0.0, 0.0, 0.0),
    17: (-14.50961, -1.639917e-02, 2.591595e-03, -2.240172e-03, 1.124876e-03, -3.056721e-04, 4.983767e-05, -5.122873e-06, 3.353032e-07, -1.357273e-08, 3.099611e-10, -3.054849e-12, 0.0, 0.0, 0.0),
    18: (-1.093199, -2.158962e-02, -2.583902e-03, 8.888956e-04, 1.624636e-05, -3.584444e-05, 6.445187e-06, -5.959864e-07, 3.316408e-08, -1.138396e-09, 2.307919e-11, -2.405546e-13, 8.489718e-16, 0.0, 0.0),
    19: (0.134791, -2.480285e-02, 2.399066e-03, 1.009409e-04, -4.215973e-05, 3.854811e-06, -2.728615e-07, 2.976354e-08, -2.95059e-09, 1.850198e-10, -7.104349e-12, 1.644166e-13, -2.119515e-15, 1.174146e-17, 0.0),
    20: (-33.70399, -3.430294e-02, 4.956617e-03, 2.137149e-04, -1.591913e-04, 2.421052e-05, -2.067445e-06, 1.138488e-07, -4.184884e-09, 1.008549e-10, -1.444533e-12, 7.451961e-15, 1.08961e-16, -2.042882e-18, 1.025503e-20),
    21: (-1.099437, -2.654643e-02, 4.868177e-03, -6.400313e-04, 6.246251e-05, -4.744754e-06, 2.834286e-07, -1.307518e-08, 4.524637e-10, -1.137688e-11, 2.00076e-13, -2.322551e-15, 1.595046e-17, -4.901886e-20, 7.030999e-26),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
}  # number: front surface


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
