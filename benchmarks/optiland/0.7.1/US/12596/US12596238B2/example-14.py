"""US12596238B2/example-14: camera lens, 14 elements, 3.33 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 3.33 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.5274, 3.6212, (1.94732, 6.95)),  # 1
    (31.2893, 9.3837, None),
    (29.0108, 11.9107, (2.45627, 3.72)),
    (13.0364, 7.3557, None),
    (-3190.0339, 4.3374, (1.94732, 6.95)),  # 5
    (16.3596, 2.8213, None),
    (34.6421, 1.7754, (1.94732, 6.95)),
    (20.2173, 4.5996, None),
    (-12.6405, 2.3914, (1.43023, 22.04)),
    (111.9484, 7.7694, (1.86146, 5.84)),  # 10
    (-21.2531, 3.8278, None),
    (31.7882, 17.7601, (1.42625, 24.99)),
    (-28.4769, 9.9287, None),
    (INF, 1.2028, None),  # 14: stop
    (-11.5002, 0.8897, (1.43023, 22.04)),  # 15
    (-10.9353, 0.6096, None),
    (13.8387, 4.7663, (1.42625, 24.99)),
    (-9.7038, 0.8063, (1.80944, 6.9)),
    (-481.5757, 0.2627, None),
    (52.9806, 3.1975, (1.43023, 22.04)),  # 20
    (-13.4856, 0.4395, None),
    (-51.9592, 0.7146, (1.78784, 12.21)),
    (42.8394, 1.4951, (1.64722, 12.33)),
    (143.4324, 0.3573, None),
    (23.5249, 5.1655, (1.4861, 19.45)),  # 25
    (-14.3922, 1.0, None),
    (INF, 1.0, (1.5005, 13.45)),
    (INF, 7.8735, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    5: (-28755175.0, -5.8554269e-20, 3.0520879e-05, 7.2636638e-06, -1.6412073e-07, -8.9613245e-08, 2.8924375e-09, 5.6460538e-10, -4.7946793e-11, -2.0866212e-12, 3.2593959e-13, 5.0548453e-15, -1.1482316e-15, -7.6917211e-18, 2.2031689e-18, 6.7598339e-21, -2.2003981e-21, -2.6173272e-24, 8.9947693e-25),
    6: (0.0330634, 3.7548157e-20, -4.8854513e-05, 6.2712275e-05, -1.0140173e-07, -2.0037866e-06, 9.7832447e-08, 3.5852832e-08, -1.9008654e-09, -4.0521147e-10, 1.2424879e-11, 2.8983218e-12, 2.4516021e-15, -1.2593993e-14, -3.9988762e-16, 3.0148875e-17, 1.7553037e-18, -3.0345064e-20, -2.413826e-21),
    25: (1.9707887, 3.0355591e-20, -5.9477468e-05, -2.7707203e-05, -1.8073505e-05, 1.4135437e-06, 2.7676626e-06, -4.0024615e-08, -2.2455093e-07, 5.4395342e-11, 1.045539e-08, 4.4804369e-11, -2.927155e-10, -1.6127291e-12, 4.8867287e-12, 2.4233044e-14, -4.4912689e-14, -1.3880068e-16, 1.752585e-16),
    26: (-2.1101276, -7.8383144e-20, -3.5316489e-05, 6.3789879e-06, -1.7819768e-05, 1.0884821e-06, 1.2683036e-06, -1.1287015e-07, -3.3725638e-08, 6.0155549e-09, -5.1654686e-10, -1.9162116e-10, 5.7568354e-11, 3.6331227e-12, -1.5335371e-12, -3.766238e-14, 1.8518273e-14, 1.6373315e-16, -8.7381202e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12596238B2/example-14")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))
