# Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.75

- lens: US6097537A/example-1
- source: US6097537A
- example: Working example 1, Tables 1A and 1B, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, even asphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light passes a group of
lenses twice, there and back from a concave mirror, and makes an image beside the axis. A second
group, with the stop inside, focuses it on the wafer. Lenses of fused silica and calcium fluoride,
two aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.56033.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 136.1 from surface 1.
- Stop: surface 53.
- Numerical aperture at the object 0.1875.
- Field: object heights up to 69.76.
- Image: surface 66, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -121.622282 | mirror | flat mirror, drawn straight |
| 2 | sphere | -1967.58802 | -36.3 | SiO2 |  |
| 3 | sphere | 461.23833 | -0.10692 | air |  |
| 4 | sphere | -264.03622 | -44 | SiO2 |  |
| 5 | sphere | -1512.13989 | -131.494209 | air |  |
| 6 | sphere | 1221.82968 | -29.7 | SiO2 |  |
| 7 | sphere | -25338.03804 | -0.299345 | air |  |
| 8 | sphere | -664.00557 | -27.5 | SiO2 |  |
| 9 | sphere | -148.84974 | -24.814835 | air |  |
| 10 | sphere | -251.86051 | -49.5 | SiO2 |  |
| 11 | sphere | 360.39841 | -0.1 | air |  |
| 12 | sphere | 482.78552 | -18.7 | SiO2 |  |
| 13 | sphere | -281.19596 | -5.034093 | air |  |
| 14 | sphere | -563.37964 | -27.5 | SiO2 |  |
| 15 | sphere | -2045.99337 | -20.46 | air |  |
| 16 | sphere | 235.10356 | -18.7 | SiO2 |  |
| 17 | sphere | -4300.32289 | -1.59426 | air |  |
| 18 | sphere | -426.84111 | -27.5 | SiO2 |  |
| 19 | sphere | 4351.96037 | -13.911919 | air |  |
| 20 | sphere | 209.48701 | -19.8 | SiO2 |  |
| 21 | sphere | 296.68194 | -31.698975 | air |  |
| 22 | sphere | 328.68841 | 31.698975 | mirror | concave mirror |
| 23 | sphere | 296.68194 | 19.8 | SiO2 |  |
| 24 | sphere | 209.48701 | 13.911919 | air |  |
| 25 | sphere | 4351.96037 | 27.5 | SiO2 |  |
| 26 | sphere | -426.84111 | 1.59426 | air |  |
| 27 | sphere | -4300.32289 | 18.7 | SiO2 |  |
| 28 | sphere | 235.10356 | 20.46 | air |  |
| 29 | sphere | -2045.99337 | 27.5 | SiO2 |  |
| 30 | sphere | -563.37964 | 5.034093 | air |  |
| 31 | sphere | -281.19596 | 18.7 | SiO2 |  |
| 32 | sphere | 482.78552 | 0.1 | air |  |
| 33 | sphere | 360.39841 | 49.5 | SiO2 |  |
| 34 | sphere | -251.86051 | 24.814835 | air |  |
| 35 | sphere | -148.84974 | 27.5 | SiO2 |  |
| 36 | sphere | -664.00557 | 0.299345 | air |  |
| 37 | sphere | -25338.03804 | 29.7 | SiO2 |  |
| 38 | sphere | 1221.82968 | 131.494209 | air |  |
| 39 | sphere | -1512.13989 | 44 | SiO2 |  |
| 40 | sphere | -264.03622 | 0.10692 | air |  |
| 41 | sphere | 461.23833 | 36.3 | SiO2 |  |
| 42 | sphere | -1967.58802 | 414.335315 | air |  |
| 43 | even asphere | 6876.44925 | 44 | SiO2 |  |
| 44 | sphere | -488.24425 | 98.273364 | air |  |
| 45 | sphere | 949.54747 | 23.1 | SiO2 |  |
| 46 | sphere | 380 | 10.438319 | air |  |
| 47 | sphere | 824.6083 | 49.5 | SiO2 |  |
| 48 | sphere | -11352.29016 | 254.550884 | air |  |
| 49 | sphere | -51712.00506 | 26.4 | SiO2 |  |
| 50 | sphere | 310.24257 | 6.440918 | air |  |
| 51 | sphere | 378.70003 | 61.6 | SiO2 |  |
| 52 | sphere | -835.09235 | 86.082771 | air |  |
| 53 | sphere | infinity | 37.011572 | air |  |
| 54 | sphere | 312.99786 | 27.5 | SiO2 |  |
| 55 | even asphere | 317.35784 | 4.76103 | air |  |
| 56 | sphere | 265.14846 | 49.5 | SiO2 |  |
| 57 | sphere | -2270.69764 | 15.548079 | air |  |
| 58 | sphere | 231.99665 | 60.5 | SiO2 |  |
| 59 | sphere | -14822.69804 | 67.603735 | air |  |
| 60 | sphere | 143.66448 | 36.3 | SiO2 |  |
| 61 | sphere | 827.0647 | 10.206244 | air |  |
| 62 | sphere | -5784.09653 | 13.2 | SiO2 |  |
| 63 | sphere | 404.40593 | 0.1 | air |  |
| 64 | sphere | 185.03629 | 49.5 | SiO2 |  |
| 65 | sphere | 2867.73663 | 6 | air |  |
| 66 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 43 | 0 | -4.46592E-09 | -4.53957E-15 | -2.05385E-19 | -4.85866E-24 |
| 55 | 0 | 1.30299E-08 | 1.08307E-13 | 1.07069E-18 | 1.32127E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: H is printed. The slit on the wafer is 25 mm x 6.6 mm, outside the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
