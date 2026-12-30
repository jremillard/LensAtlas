"""Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 38.22  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    21: (0.0, 1.52508e-08, -1.1662e-13, 7.83384e-17, 1.59899e-20, -7.22908e-24, 7.28881e-28),
    23: (0.0, -9.23147e-10, 2.25315e-13, -1.26393e-16, 1.58659e-20, -3.51522e-25, -1.11972e-28),
    25: (0.0, 2.55822e-08, -3.55557e-13, -2.21879e-17, 3.25041e-21, -8.20304e-25, 7.97702e-29),
    28: (0.0, 2.53064e-09, -1.33794e-12, -1.10469e-17, -3.76252e-22, -1.29137e-26, 1.08061e-30),
    32: (0.0, -6.72468e-08, 2.25146e-12, 6.88454e-17, -3.98582e-22, 8.75403e-26, -5.59169e-30),
    41: (0.0, -1.73609e-08, -2.19959e-12, -7.14521e-17, -7.6208e-21, 1.14026e-24, -1.21463e-28),
    45: (0.0, 9.12071e-08, -2.97373e-12, -1.19624e-15, 1.37621e-19, 2.30309e-23, -9.52224e-28),
    51: (0.0, -6.8574e-08, -1.94597e-11, 4.2464e-15, -1.12292e-17, 5.33395e-21, -1.49893e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (312.337, 18.0, 1.5593),  # 1
    (9682.901, 83.0, 1.00031429),
    (0.0, 0.0, "mirror"),
    (0.0, -414.787, 1.00031429),
    (-405.553, -22.0, 1.5593),  # 5
    (-2462.671, -41.117, 1.00031429),
    (203.797, -13.0, 1.5593),
    (1424.672, -33.321, 1.00031429),
    (176.135, -14.0, 1.5593),
    (480.495, -16.562, 1.00031429),  # 10
    (241.213, 16.562, "mirror"),
    (480.495, 14.0, 1.5593),
    (176.135, 33.321, 1.00031429),
    (1424.672, 13.0, 1.5593),
    (203.797, 41.117, 1.00031429),  # 15
    (-2462.671, 22.0, 1.5593),
    (-405.553, 409.787, 1.00031429),
    (0.0, 0.0, 1.00031429),
    (0.0, -70.541, "mirror"),
    (0.0, -59.941, 1.00031429),  # 20
    (-190.019, -20.601, 1.5593),
    (-179.904, -6.323, 1.00031429),
    (-210.098, -39.347, 1.5593),
    (473.115, -103.837, 1.00031429),
    (3696.826, -15.0, 1.5593),  # 25
    (-1457.621, -116.884, 1.00031429),
    (245.073, -15.478, 1.5593),
    (470.016, -119.416, 1.00031429),
    (-211.145, -46.407, 1.5593),
    (390.083, -41.6, 1.00031429),  # 30
    (214.849, -15.0, 1.5593),
    (-152.91, -22.009, 1.00031429),
    (-456.248, -36.555, 1.5593),
    (231.784, -1.0, 1.00031429),
    (3335.791, -13.249, 1.5593),  # 35
    (798.419, -1.0, 1.00031429),
    (0.0, -4.033, 1.00031429),
    (-158.376, -46.695, 1.5593),
    (-286.107, -1.0, 1.00031429),
    (-172.677, -12.0, 1.5593),  # 40
    (-126.53, -15.768, 1.00031429),
    (-216.243, -41.405, 1.5593),
    (241.0, -1.0, 1.00031429),
    (-92.147, -44.386, 1.5593),
    (-251.015, -2.21, 1.00031429),  # 45
    (-162.887, -24.949, 1.5593),
    (0.0, 0.0, 1.00031429),
    (0.0, -10.701, 1.5593),
    (0.0, 0.0, 1.00031429),
    (0.0, -11.0, 1.5593),  # 50
    (556.157, 0.0, 1.00031429),
    (0.0, -6.0, 1.5593),
    (0.0, -12.0, 1.00031429),  # 53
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
