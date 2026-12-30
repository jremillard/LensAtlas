"""Wide-angle lens, 7 elements, 4.41 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.09142448, -0.06884655, 0.0674808, -0.04456018, 0.0170389, -0.002916918, -0.0001662958, 0.0001346107, -1.386192e-05),
    2: (0.0, 0.08169247, -0.01614422, -0.01335855, 0.05111209, -0.06255486, 0.03872523, -0.01211653, 0.001484534, 1.266272e-05),
    3: (0.0, -0.08131085, 0.1211228, -0.3194752, 0.6223224, -0.8027952, 0.6470218, -0.314152, 0.08363369, -0.009252885),
    4: (0.0, -0.1051246, 0.1570491, -0.4471011, 0.9298553, -1.262144, 1.072306, -0.5455067, 0.1499248, -0.01647224),
    6: (0.0, -0.01625675, -0.09782568, 0.3237385, -0.7634999, 1.10473, -1.004307, 0.5557794, -0.1711312, 0.02253404),
    7: (2.775143, -0.02505735, -0.03479284, 0.04545957, -0.03049134, -0.02604688, 0.06295606, -0.04784134, 0.01688995, -0.002359519),
    8: (0.0, -0.1852683, 0.4297653, -0.6569296, 0.666667, -0.4018237, 0.1415824, -0.02699725, 0.00211678, 1e-05),
    9: (0.0, -0.1826499, 0.3321773, -0.4844002, 0.4315165, -0.2290185, 0.07451088, -0.01466772, 0.001605597, -7.486622e-05),
    10: (0.0, 0.1546948, -0.1703613, 0.1072957, -0.05026992, 0.01858137, -0.005212136, 0.00101405, -0.0001205488, 6.510047e-06),
    11: (0.0, 0.08937599, -0.02215601, 0.004214381, -0.007917523, 0.005529895, -0.001700216, 0.0002703765, -2.201454e-05, 7.320648e-07),
    12: (-10.50193, 0.01583719, -0.06555494, 0.05418326, -0.03131891, 0.01123206, -0.00244199, 0.0003185596, -2.317981e-05, 7.263738e-07),
    13: (-8.47852, -0.04761329, 0.01663649, -0.009675492, 0.003463087, -0.000753078, 0.0001041077, -8.883984e-06, 4.217292e-07, -8.446763e-09),
    14: (0.0, -0.1661793, 0.08923855, -0.02675124, 0.004938137, -0.0005781215, 4.308855e-05, -1.984404e-06, 5.156225e-08, -5.789449e-10),
    15: (0.0, -0.08970432, 0.03582294, -0.008551046, 0.001271425, -0.0001231789, 7.791369e-06, -3.106068e-07, 7.091847e-09, -7.08193e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.1318, 0.3612, 1.614),  # 1
    (-5.864, 0.015, None),
    (2.1185, 0.4171, 1.544),
    (2.9266, 0.2138, None),
    (0.0, 0.2956, None),  # 5
    (11.2998, 0.7119, 1.535),
    (-3.3882, 0.8107, None),
    (-1.7411, 0.35, 1.671),
    (-4.4001, 0.015, None),
    (-16.0844, 0.7839, 1.544),  # 10
    (-2.6672, 0.0378, None),
    (1.6196, 0.5686, 1.671),
    (1.4437, 0.5786, None),
    (33.2409, 0.7, 1.535),
    (4.469, 0.3, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.4751, None),  # 17
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
